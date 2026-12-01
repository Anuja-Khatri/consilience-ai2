"""The CodeScientist reviewer (rules codescientist-review-1.0): planted defects, clean
controls, verdict grammar, receipts and determinism. Synthetic and true by construction,
except the last test, which reads the released Table 4 archive when it is in the cache."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest

from consilience_ai2.audit.adapters import Tree
from consilience_ai2.cli import main as cli_main
from consilience_ai2.review import PlanIndex, markdown, review_experiment
from consilience_ai2.review.engine import dumps
from consilience_ai2.review.rules import RULES, RULES_VERSION, VERDICTS

_spec = importlib.util.spec_from_file_location("planted", Path(__file__).with_name("planted.py"))
planted = importlib.util.module_from_spec(_spec)
sys.modules["planted"] = planted
_spec.loader.exec_module(planted)  # type: ignore[union-attr]

EXPECTED = {
    "clean": [],
    "clean_rows": [],
    "c1_notfound": ["C1-NOTFOUND"],
    "c1_contra": ["C1-CONTRA"],
    "c2_cb": ["C2-CB"],
    "c2_log": ["C2-LOG"],
    "c2_act": ["C2-ACT"],
    "c3_n": ["C3-N"],
    "c3_b": ["C3-B"],
    "c3_o": ["C3-O"],
    "c3_h": ["C3-H"],
}


@pytest.fixture(scope="module")
def reviewed(tmp_path_factory):
    root = tmp_path_factory.mktemp("planted")
    for n in planted.DEFECTS:
        planted.build(root, n)
    plans = PlanIndex(planted.plan_repo(root, list(planted.DEFECTS)))
    return root, plans, {n: review_experiment(Tree(root=root / n), plans, exp_id=n)
                         for n in planted.DEFECTS}


@pytest.mark.parametrize("name", sorted(EXPECTED))
def test_exactly_the_planted_rule_fires(reviewed, name):
    rec = reviewed[2][name]
    assert rec["reasons"] == EXPECTED[name], json.dumps(rec["flags"], indent=1)[:3000]
    assert rec["verdict"] == ("flag" if EXPECTED[name] else "no flag found")


def test_every_rule_has_a_planted_defect():
    assert {r for rs in EXPECTED.values() for r in rs} == set(RULES)


def test_missing_results_is_undecidable(reviewed):
    rec = reviewed[2]["undecidable"]
    assert rec["verdict"] == "undecidable"
    assert "results.json" in rec["undecidable_reason"]


def test_verdict_grammar_is_kill_only(reviewed):
    for rec in reviewed[2].values():
        assert rec["verdict"] in VERDICTS
        text = dumps(rec).lower() + markdown(rec).lower()
        for word in ('"correct"', "verified true", '"valid"'):
            assert word not in text


def test_every_flag_carries_a_receipt(reviewed):
    for rec in reviewed[2].values():
        for f in rec["flags"]:
            assert f["rule"] in RULES and f["rule_version"] == RULES_VERSION
            assert f["rule_text"] == RULES[f["rule"]]
            assert f["evidence"] and all("file" in e for e in f["evidence"])
            assert "report" in f
        for i in rec["inputs"]:
            assert len(i["sha256"]) == 64


def test_c1_outcomes_on_clean_controls(reviewed):
    clean = reviewed[2]["clean"]["c1"]
    assert clean["counts"].get("not found", 0) == 0
    assert clean["counts"].get("exact", 0) + clean["counts"].get("precision", 0) >= 3
    outcomes = {n["text"]: n["outcome"] for n in clean["numbers"]}
    assert outcomes["0.25"] == "derivable"          # difference of the two means
    rows = reviewed[2]["clean_rows"]["c1"]["numbers"]
    by = {n["text"]: n for n in rows}
    assert by["50\\%"]["outcome"] == "derivable"   # grouped mean of a boolean field
    assert by["50\\%"]["source"]["kind"] == "mean"


def test_contradiction_names_the_key(reviewed):
    f = reviewed[2]["c1_contra"]["flags"][0]
    assert f["evidence"][0]["key"] == "statistics.mean_experimental"
    assert "0.38" in f["report"]["excerpt"]


def test_graph_agent_mirror_names_the_components(reviewed):
    act = reviewed[2]["c2_act"]["c2"]["action"]
    assert act["applicable"] and act["reach_action"] == []
    assert "GraphMemory" in act["located"]
    clean = reviewed[2]["clean"]["c2"]["action"]
    assert "GraphMemory" in clean["reach_action"]


def test_output_is_deterministic(reviewed):
    root, plans, recs = reviewed
    again = review_experiment(Tree(root=root / "c2_act"), plans, exp_id="c2_act")
    assert dumps(again) == dumps(recs["c2_act"])


def test_cli_writes_receipts_and_exit_code(reviewed, tmp_path, capsys):
    root, plans, _ = reviewed
    code = cli_main(["review", "codescientist", str(root / "clean"),
                     "--plan-repo", str(plans.repo), "--out", str(tmp_path)])
    assert code == 0
    assert (tmp_path / "clean.json").is_file() and (tmp_path / "clean.md").is_file()
    code = cli_main(["review", "codescientist", str(root / "c3_n"),
                     "--plan-repo", str(plans.repo), "--out", str(tmp_path)])
    assert code == 1
    assert "flag C3-N" in capsys.readouterr().out


def test_without_plan_files_c2_is_not_applicable(reviewed):
    root, _, _ = reviewed
    rec = review_experiment(Tree(root=root / "clean"), None, exp_id="clean")
    assert rec["c2"]["applicable"] is False


def _cache_examples() -> Path | None:
    try:
        from consilience_ai2.fetch import require
        base = require("codescientist-example-experiments")
    except Exception:  # noqa: BLE001
        return None
    d = base.parent / "example_experiments" / "example-experiments"
    return d if d.is_dir() else None


@pytest.mark.skipif(_cache_examples() is None, reason="Table 4 archive not in the cache")
def test_paper_example_graph_never_used_is_flagged():
    """Table 4 discovery 12: 'the agents never use the graph they build' (development)."""
    from consilience_ai2.fetch import require
    d = _cache_examples()
    assert d is not None
    name = "llmgraphverificationcopy3-20250204-151006"
    rec = review_experiment(Tree(root=d / name), PlanIndex(require("codescientist")),
                            exp_id=name)
    assert "C2-ACT" in rec["reasons"]
    assert set(rec["c2"]["action"]["located"]) >= {"KnowledgeGraph", "verify_triple"}
