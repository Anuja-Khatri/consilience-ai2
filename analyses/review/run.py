#!/usr/bin/env python3
"""The CodeScientist reviewer runs R1, R2 and R3, and ``results/review.json``.

    python analyses/review/run.py r1        # Table 4 archive (development)
    python analyses/review/run.py r2        # the full50 raw runs (frozen rules, unseen data)
    python analyses/review/run.py results   # R3 and every metric -> results/review.json

Reads only fetched data (``consilience_ai2.fetch.require``), in place from the zip
archives. No network, no model. Re-running on the same data gives the same bytes.

Writes:

- ``docs/codescientist-reviewer/receipts/table4/<dir>.{json,md}`` (R1) and
  ``docs/codescientist-reviewer/receipts/full50/<dir>.{json,md}`` (R2);
- ``analyses/review/details/r1.json``, ``r2.json`` and ``r3.json``;
- ``results/review.json`` (``write_results("review", ...)``).

``r2`` refuses to run unless ``docs/codescientist-reviewer/PREREGISTRATION.md`` is
committed and the rules in ``consilience_ai2/review/`` are unchanged since that commit.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import zipfile
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "analyses" / "audit"))

from consilience_ai2.audit.adapters import Tree  # noqa: E402
from consilience_ai2.core.results import metric, write_results  # noqa: E402
from consilience_ai2.fetch import require  # noqa: E402
from consilience_ai2.review import PlanIndex, review_experiment, write_receipts  # noqa: E402
from consilience_ai2.review.c1 import R3_CLASSES  # noqa: E402
from consilience_ai2.review.rules import RULES, RULES_VERSION  # noqa: E402

DOCS = REPO / "docs" / "codescientist-reviewer"
RECEIPTS = DOCS / "receipts"
DETAILS = HERE / "details"
PREREG = DOCS / "PREREGISTRATION.md"
EXAMPLES_PREFIX = "example-experiments/"
SRC_T4 = "fetch:codescientist-example-experiments + fetch:codescientist (data/, example_papers/)"
SRC_F50 = "fetch:codescientist-full50 + fetch:codescientist (data/)"
DEV = "development: the rules were written while looking at these 20 directories"
FROZEN = "frozen rules codescientist-review-1.0, unseen data, descriptive (no human verdicts)"
LABEL_T4 = "development"
LABEL_F50 = "frozen rules, unseen data, descriptive"
_DIR_RX = re.compile(r"^(?P<idea>[a-z]+?)copy\d+")


def _dump(obj) -> str:
    return json.dumps(obj, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n"


def idea_of(dirname: str) -> str:
    m = _DIR_RX.match(dirname)
    if not m:
        raise ValueError(dirname)
    return m.group("idea")


@lru_cache(maxsize=1)
def plans() -> PlanIndex:
    return PlanIndex(require("codescientist"))


@lru_cache(maxsize=1)
def table4() -> list[tuple[int, str, str, str | None]]:
    """The 19 Table 4 rows, reused from the audit's development analysis (not edited)."""
    from codescientist_dev import TABLE4
    return TABLE4


def example_dirs(z: zipfile.ZipFile) -> list[str]:
    return sorted({n[len(EXAMPLES_PREFIX):].split("/", 1)[0] for n in z.namelist()
                   if n.startswith(EXAMPLES_PREFIX) and n.count("/") >= 2})


def full50_dirs(z: zipfile.ZipFile) -> tuple[str, list[str]]:
    tops = {n.split("/", 1)[0] for n in z.namelist()}
    assert len(tops) == 1, tops
    top = tops.pop() + "/"
    return top, sorted({n[len(top):].split("/", 1)[0] for n in z.namelist()
                        if n.startswith(top) and n.count("/") >= 2})


@lru_cache(maxsize=1)
def _model_patterns() -> list:
    import importlib.util
    spec = importlib.util.spec_from_file_location("check_secrets",
                                                  REPO / "scripts" / "check_secrets.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    return [rx for _, rx in mod.MODEL_IDS]


def redact(o):
    """Model identifiers in quoted report text become "[model name]". The repository's
    tracked-tree guard forbids them, and they are not needed to check a receipt."""
    if isinstance(o, str):
        for rx in _model_patterns():
            o = rx.sub("[model name]", o)
        return o
    if isinstance(o, list):
        return [redact(x) for x in o]
    if isinstance(o, dict):
        return {k: redact(v) for k, v in o.items()}
    return o


def save(rec: dict, out_dir: Path, label: str) -> None:
    write_receipts(redact(rec), out_dir, label=label)


def summary_row(rec: dict) -> dict:
    return {"dir": rec["experiment"], "verdict": rec["verdict"], "reasons": rec["reasons"],
            "undecidable_reason": rec["undecidable_reason"],
            "plan_found": rec["plan"] is not None, "report_kind": rec["report"]["kind"],
            "c1_applicable": rec["c1"].get("applicable", False),
            "c1_counts": rec["c1"].get("counts", {}),
            "c2_applicable": rec["c2"].get("applicable", False),
            "c2_action_applicable": (rec["c2"].get("action") or {}).get("applicable", False),
            "c3_applicable": rec["c3"].get("applicable", False),
            "rule_counts": dict(Counter(f["rule"] for f in rec["flags"])),
            "c1_unreconciled": [
                {"text": n["text"], "line": n["line"], "outcome": n["outcome"],
                 "r3": n.get("r3", {}).get("class")}
                for n in rec["c1"].get("numbers", []) if n["outcome"] in
                ("not found", "contradicted")]}


# --------------------------------------------------------------------------- R1


def run_r1() -> dict:
    z = zipfile.ZipFile(require("codescientist-example-experiments"))
    dirs = example_dirs(z)
    out_dir = RECEIPTS / "table4"
    rows = []
    for d in dirs:
        rec = review_experiment(Tree(zf=z, prefix=EXAMPLES_PREFIX + d), plans(), exp_id=d)
        save(rec, out_dir, LABEL_T4)
        rows.append(summary_row(rec))
    by_idea = {idea_of(r["dir"]): r for r in rows}
    t4 = []
    for num, idea, human, reason in table4():
        r = by_idea[idea]
        t4.append({"table4": num, "idea": idea, "dir": r["dir"], "human": human,
                   "reason": reason, "verdict": r["verdict"], "reasons": r["reasons"]})
    extra = sorted(set(by_idea) - {i for _, i, _, _ in table4()})
    # the PDF route: every example_papers PDF, read with pdftotext in place of the LaTeX
    repo = require("codescientist")
    pdfs = sorted(list((repo / "example_papers").glob("*.pdf")) +
                  list((repo / "example_papers" / "rejected_papers").glob("*.pdf")))
    pdf_rows = []
    for p in pdfs:
        stem = p.name.split(".")[1]
        match = [d for d in dirs if re.match(r"(?:simple|basic)?" + stem, d)]
        if len(match) != 1:
            pdf_rows.append({"pdf": p.name, "dir": None})
            continue
        d = match[0]
        rel = p.relative_to(repo).as_posix()
        rec = review_experiment(Tree(zf=z, prefix=EXAMPLES_PREFIX + d), plans(), exp_id=d,
                                report_pdf=(f"codescientist/{rel}", p.read_bytes()))
        tex = next(r for r in rows if r["dir"] == d)
        pdf_rows.append({"pdf": p.name, "dir": d, "verdict": rec["verdict"],
                         "reasons": rec["reasons"], "tex_verdict": tex["verdict"],
                         "tex_reasons": tex["reasons"],
                         "c1_counts": rec["c1"].get("counts", {})})
    info = {"rules_version": RULES_VERSION, "label": LABEL_T4, "dirs": rows, "table4": t4,
            "extra_dirs": [by_idea[i]["dir"] for i in extra], "n_pdfs": len(pdfs),
            "pdf_route": pdf_rows}
    DETAILS.mkdir(exist_ok=True)
    (DETAILS / "r1.json").write_text(_dump(info), encoding="utf-8")
    return info


# --------------------------------------------------------------------------- R2


def _prereg_guard() -> str:
    """The commit of the preregistration; refuse when it is missing, or when the rules
    changed after it."""
    def git(*a: str) -> str:
        return subprocess.run(["git", *a], cwd=REPO, capture_output=True, text=True,
                              check=True).stdout.strip()
    rel = PREREG.relative_to(REPO).as_posix()
    commit = git("log", "-1", "--format=%H", "--", rel)
    if not commit:
        raise SystemExit("r2: PREREGISTRATION.md is not committed; refusing to run")
    changed = git("diff", "--name-only", commit, "--", "consilience_ai2/review")
    if changed:
        raise SystemExit(f"r2: rules changed since the preregistration commit: {changed}")
    return commit


def run_r2() -> dict:
    commit = _prereg_guard()
    z = zipfile.ZipFile(require("codescientist-full50"))
    top, dirs = full50_dirs(z)
    zt4 = zipfile.ZipFile(require("codescientist-example-experiments"))
    t4 = set(example_dirs(zt4))
    unseen = [d for d in dirs if d not in t4]
    out_dir = RECEIPTS / "full50"
    rows = []
    for d in unseen:
        rec = review_experiment(Tree(zf=z, prefix=top + d), plans(), exp_id=d)
        save(rec, out_dir, LABEL_F50)
        rows.append(summary_row(rec))
        print(f"{d}: {rec['verdict']} {' '.join(rec['reasons'])}", file=sys.stderr)
    info = {"rules_version": RULES_VERSION, "label": LABEL_F50, "prereg_commit": commit,
            "dirs_in_archive": len(dirs), "excluded_table4_dirs": sorted(set(dirs) & t4),
            "dirs": rows}
    DETAILS.mkdir(exist_ok=True)
    (DETAILS / "r2.json").write_text(_dump(info), encoding="utf-8")
    return info


# --------------------------------------------------------------------------- R3 + results


def r3(info: dict) -> dict:
    items = [{"dir": r["dir"], **n} for r in info["dirs"] for n in r["c1_unreconciled"]]
    counts = Counter(i["r3"] for i in items)
    return {"n": len(items), "counts": {c: counts.get(c, 0) for c in R3_CLASSES},
            "by_outcome": dict(Counter(i["outcome"] for i in items)), "items": items}


DESC = {
    "r1.dirs_example_experiments": "experiment directories in the Table 4 archive",
    "r1.pdfs_example_papers": "report PDFs in example_papers/",
    "r1.table4_rows_matched": "Table 4 rows matched to a directory",
    "r1.extra_dirs": "directories with no Table 4 row (basicknowledgesharing)",
    "r1.flagged": "Table 4 archive experiments flagged",
    "r1.verdict.no_flag_found": "Table 4 archive experiments with no flag found",
    "r1.verdict.undecidable": "Table 4 archive experiments undecidable",
    "r1.accepted_flagged": "accepted discoveries flagged",
    "r1.rejected_flagged": "rejected discoveries flagged",
    "r1.graph_case_c2act": "the graph case (discovery 12) flagged by C2-ACT",
    "r1.pdf_route_same_verdict": "PDF route gives the same verdict as the LaTeX route",
    "r2.dirs_in_archive": "completed directories in the full50 archive",
    "r2.excluded_table4": "full50 directories excluded because they are in the Table 4 archive",
    "r2.reviewed": "raw runs reviewed",
    "r2.verdict.flag": "raw runs flagged",
    "r2.verdict.no_flag_found": "raw runs with no flag found",
    "r2.verdict.undecidable": "raw runs undecidable",
    "r2.c1_applicable": "raw runs where C1 applies (report and results.json readable)",
    "r2.c1_reports_not_reconciling": "reports stating at least one number that does not reconcile",
    "r2.c2_applicable": "raw runs where C2 applies (plan record and parseable code)",
    "r2.c2_components_not_invoked": "plans naming a component the run never shows invoked (C2-CB or C2-LOG)",
    "r2.c2_action_applicable": "agent runs where C2-ACT applies",
    "r2.c2_act_flagged": "agent runs whose tested component never reaches the actions",
    "r2.c3_applicable": "raw runs where C3 applies",
    "r2.c3_setups_not_reconciling": "setups that do not reconcile (any C3 flag)",
    "synthetic.planted_caught": "planted defects caught by exactly the planted rule",
    "synthetic.clean_no_flag": "clean controls with no flag found",
}


def _desc(mid: str) -> str:
    if mid in DESC:
        return DESC[mid]
    m = re.match(r"r1\.(accepted|rejected)\.(.+)", mid)
    if m:
        return f"{m.group(1)} discoveries flagged by {m.group(2).upper()}"
    m = re.match(r"r2\.rule\.(.+)", mid)
    if m:
        return f"raw runs flagged by {m.group(1).upper()}"
    m = re.match(r"r[12]\.c1\.(.+)", mid)
    if m:
        return f"report numbers with C1 outcome '{m.group(1).replace('_', ' ')}'"
    m = re.match(r"r3\.(dev|frozen)\.(\w+?)(_share)?$", mid)
    if m:
        cls = next(c for c, v in R3_SLUG.items() if v == m.group(2))
        return (f"share of unreconciled numbers classed '{cls}'" if m.group(3) else
                f"unreconciled numbers classed '{cls}'")
    return mid


R3_SLUG = dict(zip(R3_CLASSES, ("derived_undeclared", "formatting", "rounding",
                                "true_mismatch"), strict=True))


def _m(mid, value, n, split, source, caveats, **kw):
    return metric(f"review.{mid}", value, n=n, source=source, dev_or_heldout=split,
                  caveats=caveats, description=_desc(mid), **kw)


def run_results() -> None:
    r1 = json.loads((DETAILS / "r1.json").read_text(encoding="utf-8"))
    r2p = DETAILS / "r2.json"
    r2 = json.loads(r2p.read_text(encoding="utf-8")) if r2p.exists() else None
    ms = []
    # R1: counts in the folders, then flags against the human verdicts
    cav = [DEV]
    ms.append(_m("r1.dirs_example_experiments", len(r1["dirs"]), None, "descriptive", SRC_T4,
                 ["directories in the example-experiments archive"], unit="directories"))
    ms.append(_m("r1.pdfs_example_papers", r1["n_pdfs"], None, "descriptive", SRC_T4,
                 ["report PDFs in example_papers/ and example_papers/rejected_papers/"],
                 unit="PDFs"))
    ms.append(_m("r1.table4_rows_matched", len(r1["table4"]), None, "descriptive", SRC_T4,
                 ["Table 4 rows matched to a directory by idea name"], unit="discoveries"))
    ms.append(_m("r1.extra_dirs", len(r1["extra_dirs"]), None, "descriptive", SRC_T4,
                 ["directories in the archive with no Table 4 row"], unit="directories"))
    n_all = len(r1["dirs"])
    flagged = [r for r in r1["dirs"] if r["verdict"] == "flag"]
    ms.append(_m("r1.flagged", len(flagged), n_all, "dev", SRC_T4, cav, unit="experiments"))
    for v in ("no flag found", "undecidable"):
        ms.append(_m(f"r1.verdict.{v.replace(' ', '_')}",
                     sum(r["verdict"] == v for r in r1["dirs"]), n_all, "dev", SRC_T4, cav,
                     unit="experiments"))
    for human, n in (("accepted", 6), ("rejected", 13)):
        rows = [t for t in r1["table4"] if t["human"] == human]
        assert len(rows) == n
        ms.append(_m(f"r1.{human}_flagged", sum(t["verdict"] == "flag" for t in rows), n,
                     "dev", SRC_T4, cav + ["19 discoveries of CodeScientist Table 4"],
                     unit="discoveries"))
        for rule in sorted(RULES):
            k = sum(rule in t["reasons"] for t in rows)
            ms.append(_m(f"r1.{human}.{rule.lower()}", k, n, "dev", SRC_T4, cav,
                         unit="discoveries"))
    graph = [t for t in r1["table4"] if t["reason"] == "built_but_unused"]
    ms.append(_m("r1.graph_case_c2act", sum("C2-ACT" in t["reasons"] for t in graph),
                 len(graph), "dev", SRC_T4,
                 cav + ["Table 4 discovery 12: the agents never use the graph they build"],
                 unit="discoveries"))
    c1 = Counter()
    for r in r1["dirs"]:
        c1.update(r["c1_counts"])
    pop = sum(c1[k] for k in ("exact", "precision", "derivable", "not found", "contradicted"))
    for k in ("exact", "precision", "derivable", "not found", "contradicted", "excluded"):
        ms.append(_m(f"r1.c1.{k.replace(' ', '_')}", c1.get(k, 0),
                     pop if k != "excluded" else None, "dev", SRC_T4,
                     cav + ["numbers in the 20 reports (LaTeX)"], unit="numbers"))
    pdf = [p for p in r1["pdf_route"] if p.get("dir")]
    ms.append(_m("r1.pdf_route_same_verdict", sum(p["verdict"] == p["tex_verdict"] for p in pdf),
                 len(pdf), "dev", SRC_T4,
                 cav + ["the same 20 directories with the report read from the PDF"],
                 unit="experiments"))
    rr = r3(r1)
    for c in R3_CLASSES:
        ms.append(_m(f"r3.dev.{R3_SLUG[c]}", rr["counts"][c], rr["n"], "dev", SRC_T4,
                     cav + ["C1 not found and contradicted numbers, classified mechanically"],
                     unit="numbers"))
        if rr["n"]:
            ms.append(_m(f"r3.dev.{R3_SLUG[c]}_share",
                         round(100 * rr["counts"][c] / rr["n"], 1), rr["n"], "dev", SRC_T4,
                         cav, unit="percent"))
    r3info = {"dev": rr}
    if r2 is not None:
        pre = {"prereg": f"docs/codescientist-reviewer/PREREGISTRATION.md@{r2['prereg_commit'][:7]}"}
        fc = [FROZEN]
        rows = r2["dirs"]
        n = len(rows)
        ms.append(_m("r2.dirs_in_archive", r2["dirs_in_archive"], None, "descriptive", SRC_F50,
                     ["completed experiment directories in the full50 archive"],
                     unit="directories", **pre))
        ms.append(_m("r2.excluded_table4", len(r2["excluded_table4_dirs"]), None, "descriptive",
                     SRC_F50, ["full50 directories that are also in the Table 4 archive"],
                     unit="directories", **pre))
        ms.append(_m("r2.reviewed", n, None, "descriptive", SRC_F50, fc, unit="experiments",
                     **pre))
        for v in ("flag", "no flag found", "undecidable"):
            ms.append(_m(f"r2.verdict.{v.replace(' ', '_')}", sum(r["verdict"] == v for r in rows),
                         n, "descriptive", SRC_F50, fc, unit="experiments", **pre))
        c1a = [r for r in rows if r["c1_applicable"]]
        ms.append(_m("r2.c1_applicable", len(c1a), n, "descriptive", SRC_F50, fc,
                     unit="experiments", **pre))
        ms.append(_m("r2.c1_reports_not_reconciling",
                     sum(any(x in r["reasons"] for x in ("C1-NOTFOUND", "C1-CONTRA"))
                         for r in c1a), len(c1a), "descriptive", SRC_F50, fc,
                     unit="experiments", **pre))
        c2a = [r for r in rows if r["c2_applicable"]]
        ms.append(_m("r2.c2_applicable", len(c2a), n, "descriptive", SRC_F50, fc,
                     unit="experiments", **pre))
        ms.append(_m("r2.c2_components_not_invoked",
                     sum(any(x in r["reasons"] for x in ("C2-CB", "C2-LOG")) for r in c2a),
                     len(c2a), "descriptive", SRC_F50, fc, unit="experiments", **pre))
        acta = [r for r in rows if r["c2_action_applicable"]]
        ms.append(_m("r2.c2_action_applicable", len(acta), n, "descriptive", SRC_F50, fc,
                     unit="experiments", **pre))
        ms.append(_m("r2.c2_act_flagged", sum("C2-ACT" in r["reasons"] for r in acta),
                     len(acta), "descriptive", SRC_F50, fc, unit="experiments", **pre))
        c3a = [r for r in rows if r["c3_applicable"]]
        ms.append(_m("r2.c3_applicable", len(c3a), n, "descriptive", SRC_F50, fc,
                     unit="experiments", **pre))
        ms.append(_m("r2.c3_setups_not_reconciling",
                     sum(any(x.startswith("C3") for x in r["reasons"]) for r in c3a),
                     len(c3a), "descriptive", SRC_F50, fc, unit="experiments", **pre))
        for rule in sorted(RULES):
            ms.append(_m(f"r2.rule.{rule.lower()}", sum(rule in r["reasons"] for r in rows), n,
                         "descriptive", SRC_F50, fc, unit="experiments", **pre))
        c1 = Counter()
        for r in rows:
            c1.update(r["c1_counts"])
        pop = sum(c1[k] for k in ("exact", "precision", "derivable", "not found",
                                  "contradicted"))
        for k in ("exact", "precision", "derivable", "not found", "contradicted", "excluded"):
            ms.append(_m(f"r2.c1.{k.replace(' ', '_')}", c1.get(k, 0),
                         pop if k != "excluded" else None, "descriptive", SRC_F50, fc,
                         unit="numbers", **pre))
        rr2 = r3(r2)
        r3info["frozen_unseen"] = rr2
        for c in R3_CLASSES:
            ms.append(_m(f"r3.frozen.{R3_SLUG[c]}", rr2["counts"][c], rr2["n"], "descriptive",
                         SRC_F50, fc + ["C1 not found and contradicted numbers, classified "
                                        "mechanically"], unit="numbers", **pre))
            if rr2["n"]:
                ms.append(_m(f"r3.frozen.{R3_SLUG[c]}_share",
                             round(100 * rr2["counts"][c] / rr2["n"], 1), rr2["n"],
                             "descriptive", SRC_F50, fc, unit="percent", **pre))
    ms += synthetic_metrics()
    (DETAILS / "r3.json").write_text(_dump(r3info), encoding="utf-8")
    print(write_results("review", ms, results_dir=REPO / "results"))
    (DOCS / "NUMBERS.md").write_text(numbers_md(ms), encoding="utf-8")
    render_report(ms, r2["prereg_commit"][:7] if r2 else "not yet")


def render_report(ms: list[dict], prereg: str) -> None:
    """REPORT.md and SUMMARY_FOR_TOM.md from their templates: ``{metric_id}`` -> value, ``{n:metric_id}`` -> n.
    An unknown placeholder is an error, so no number is typed by hand."""
    by = {m["metric_id"]: m for m in ms}

    def fill(mt: re.Match) -> str:
        key = mt.group(1)
        if key == "prereg_commit":
            return f"`{prereg}`"
        if key.startswith("n:"):
            return str(by[key[2:]]["n"])
        return str(by[key]["value"])

    for name in ("REPORT", "SUMMARY_FOR_TOM"):
        tpl = (HERE / f"{name}.template.md").read_text(encoding="utf-8")
        (DOCS / f"{name}.md").write_text(re.sub(r"\{([a-z0-9_.:\-]+)\}", fill, tpl),
                                         encoding="utf-8")


def synthetic_metrics() -> list[dict]:
    """The planted-defect fixtures of tests/review (true by construction)."""
    import importlib.util
    import tempfile
    spec = importlib.util.spec_from_file_location("planted", REPO / "tests/review/planted.py")
    planted = importlib.util.module_from_spec(spec)
    sys.modules["planted"] = planted
    spec.loader.exec_module(planted)  # type: ignore[union-attr]
    with tempfile.TemporaryDirectory() as d:
        root = Path(d)
        for n in planted.DEFECTS:
            planted.build(root, n)
        pl = PlanIndex(planted.plan_repo(root, list(planted.DEFECTS)))
        recs = {n: review_experiment(Tree(root=root / n), pl, exp_id=n) for n in planted.DEFECTS}
    defects = [n for n in planted.DEFECTS if n not in ("clean", "clean_rows", "undecidable")]
    rule = {"c1_notfound": "C1-NOTFOUND", "c1_contra": "C1-CONTRA", "c2_cb": "C2-CB",
            "c2_log": "C2-LOG", "c2_act": "C2-ACT", "c3_n": "C3-N", "c3_b": "C3-B",
            "c3_o": "C3-O", "c3_h": "C3-H"}
    caught = sum(recs[n]["reasons"] == [rule[n]] for n in defects)
    clean = sum(recs[n]["verdict"] == "no flag found" for n in ("clean", "clean_rows"))
    src = "tests/review/planted.py (synthetic fixtures)"
    cav = ["synthetic: planted defects, true by construction"]
    return [_m("synthetic.planted_caught", caught, len(defects), "synthetic", src, cav,
               unit="defects"),
            _m("synthetic.clean_no_flag", clean, 2, "synthetic", src, cav, unit="controls")]


def _label(m: dict) -> str:
    if m["dev_or_heldout"] == "dev":
        return "development"
    if m["dev_or_heldout"] == "synthetic":
        return "synthetic"
    if any(c.startswith("frozen rules") for c in m["caveats"]):
        return "frozen-unseen, descriptive"
    return "descriptive"


def numbers_md(ms: list[dict]) -> str:
    L = ["# Numbers lock: the CodeScientist reviewer", "",
         "Generated by `python analyses/review/run.py results` from `results/review.json`. "
         "Do not edit by hand. Every number in REPORT.md, SUMMARY_FOR_TOM.md and the README "
         "section comes from this table, and `make lock-check` verifies it.", "",
         "Labels:", "",
         "- **development**: Table 4 archive. The rules were written while looking at it.",
         "- **frozen-unseen, descriptive**: the 93 raw runs, scored with rules v1.0 frozen in "
         "PREREGISTRATION.md. No human verdicts exist for them.",
         "- **descriptive**: a count of what is in a folder.",
         "- **synthetic**: planted fixtures, true by construction.", "",
         f"Rules: `{RULES_VERSION}`.", "",
         "| metric | value | of | label | what it counts |", "|---|---|---|---|---|"]
    for m in sorted(ms, key=lambda x: x["metric_id"]):
        v = m["value"]
        unit = "%" if m.get("unit") == "percent" else ""
        L.append(f"| `{m['metric_id']}` | {v}{unit} | {m['n'] if m['n'] is not None else ''} "
                 f"| {_label(m)} | {m.get('description', '')} |")
    L.append("")
    return "\n".join(L)


def rerender() -> None:
    """Re-write every receipt from its JSON with ``redact`` applied (idempotent)."""
    for sub, label in (("table4", LABEL_T4), ("full50", LABEL_F50)):
        for p in sorted((RECEIPTS / sub).glob("*.json")):
            save(json.loads(p.read_text(encoding="utf-8")), RECEIPTS / sub, label)


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("r1", "r2", "results", "rerender"):
        print(__doc__, file=sys.stderr)
        return 2
    {"r1": run_r1, "r2": run_r2, "results": run_results, "rerender": rerender}[argv[0]]()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
