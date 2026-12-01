"""Run C1 to C3 on one experiment and write its receipt (JSON and markdown).

The same inputs give byte-identical output: no clock, no randomness, sorted keys.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from consilience_ai2 import __version__
from consilience_ai2.audit.adapters import Tree
from consilience_ai2.review.c1 import run_c1
from consilience_ai2.review.c2 import run_c2
from consilience_ai2.review.c3 import run_c3
from consilience_ai2.review.experiment import Experiment, load_experiment
from consilience_ai2.review.plan import PlanIndex
from consilience_ai2.review.rules import RULES, RULES_VERSION

SCHEMA = 1


def verdict(flags: list[dict], ex: Experiment) -> tuple[str, str | None]:
    if flags:
        return "flag", None
    missing = []
    if ex.report is None:
        missing.append("no readable report")
    if ex.final is None:
        missing.append("no final run directory")
    if ex.results_error:
        missing.append(ex.results_error)
    if missing:
        return "undecidable", "; ".join(missing + ex.problems)
    return "no flag found", None


def review_experiment(t: Tree, plans: PlanIndex | None, exp_id: str | None = None,
                      report_pdf: tuple[str, bytes] | None = None) -> dict[str, Any]:
    ex = load_experiment(t, exp_id, report_pdf=report_pdf)
    plan = plans.get(ex.id) if plans is not None else None
    c1 = run_c1(ex)
    c2 = run_c2(ex, plan) if plans is not None else {
        "applicable": False, "reason": "plan files not supplied (--plan-repo)",
        "components": [], "flags": []}
    c3 = run_c3(ex)
    flags = c1["flags"] + c2["flags"] + c3["flags"]
    for f in flags:
        f["rule_version"] = RULES_VERSION
        f["rule_text"] = RULES[f["rule"]]
    v, why = verdict(flags, ex)
    inputs = [{"path": p, "sha256": s} for p, s in ex.inputs]
    if plan is not None and plans is not None:
        inputs += [{"path": p, "sha256": s, "role": "plan"} for p, s in plans.inputs]
    return {
        "schema": SCHEMA, "tool": "consilience-ai2 review codescientist",
        "tool_version": __version__, "rules_version": RULES_VERSION,
        "experiment": ex.id, "final_run": ex.final,
        "report": {"file": ex.report.path if ex.report else None, "kind": ex.report_kind},
        "plan": {"source": plan.source, "idea": plan.idea_name} if plan else None,
        "verdict": v, "undecidable_reason": why,
        "reasons": sorted({f["rule"] for f in flags}),
        "flags": flags,
        "c1": {k: c1[k] for k in c1 if k != "flags"},
        "c2": {k: c2[k] for k in c2 if k != "flags"},
        "c3": {k: c3[k] for k in c3 if k != "flags"},
        "problems": ex.problems,
        "inputs": inputs,
    }


def dumps(rec: dict[str, Any]) -> str:
    return json.dumps(rec, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _cell(s: Any) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ")


def markdown(rec: dict[str, Any], label: str | None = None) -> str:
    """A readable receipt. Quotes are short excerpts; paths point to the data."""
    L = [f"# Receipt: `{rec['experiment']}`", ""]
    if label:
        L += [f"Label: **{label}**.", ""]
    L += [f"- Verdict: **{rec['verdict']}**" +
          (f" ({rec['undecidable_reason']})" if rec.get("undecidable_reason") else ""),
          f"- Rules: `{rec['rules_version']}`",
          f"- Report: `{rec['report']['file']}` ({rec['report']['kind']})",
          f"- Final run: `{rec['final_run']}`",
          f"- Plan record: `{(rec.get('plan') or {}).get('source')}`", ""]
    L += ["A flag is a reason for a human look. It is not a finding that the experiment is "
          "wrong.", ""]
    if rec["flags"]:
        L += [f"## Flags ({len(rec['flags'])})", ""]
        for i, f in enumerate(rec["flags"], start=1):
            L += [f"### {i}. {f['rule']} ({f['rule_version']})", "", f"{f['message']}", ""]
            r = f.get("report") or {}
            if r.get("excerpt"):
                L += [f"Report, `{r['file']}` line {r['line']}:", "", "```text",
                      r["excerpt"], "```", ""]
            for e in f.get("evidence") or []:
                where = f"key `{e['key']}`" if e.get("key") else \
                    (f"line {e['line']}" if e.get("line") else "")
                L += [f"Evidence, `{e.get('file')}` {where}:", "", "```text",
                      _cell(e.get("excerpt")), "```", ""]
    c1 = rec["c1"]
    if c1.get("applicable"):
        L += ["## C1 number reconciliation", "",
              "| outcome | count |", "|---|---|"]
        for k in ("exact", "precision", "derivable", "not found", "contradicted", "excluded"):
            L.append(f"| {k} | {c1['counts'].get(k, 0)} |")
        L.append("")
    else:
        L += ["## C1 number reconciliation", "", f"Not applicable: {c1.get('reason')}.", ""]
    c2 = rec["c2"]
    L += ["## C2 component usage", ""]
    if c2.get("applicable"):
        L += ["| component | kind | status |", "|---|---|---|"]
        for c in c2["components"]:
            L.append(f"| {_cell(c['name'])} | {c['kind']} | {_cell(c.get('status'))} |")
        act = c2.get("action") or {}
        L += ["", "Action data flow (C2-ACT): " + (
            f"applies; components reaching the action: {act.get('reach_action') or 'none'}"
            if act.get("applicable") else f"not applicable ({act.get('reason')})"), ""]
    else:
        L += [f"Not applicable: {c2.get('reason')}.", ""]
    c3 = rec["c3"]
    L += ["## C3 setup reconciliation", ""]
    if c3.get("applicable"):
        L += ["| check | item | status |", "|---|---|---|"]
        for m in c3.get("n", []):
            L.append(f"| C3-N | {_cell(m['value'])} {_cell(m.get('unit'))} (line {m['line']}) "
                     f"| {_cell(m['status'])} |")
        for b in c3.get("baseline", []):
            L.append(f"| C3-B | {b['kind']} (line {b['line']}) | {b['status']} |")
        for o in c3.get("overlap", []):
            L.append(f"| C3-O | {_cell(o['train'])} / {_cell(o['eval'])} | {o['status']} |")
        h = c3.get("hardcoded") or {}
        L.append(f"| C3-H | R4 | {'applied, ' + str(h.get('r4_findings')) + ' finding(s)' if h.get('applicable') else 'not applicable'} |")
        L.append("")
    L += ["## Inputs", "", "| path | sha256 |", "|---|---|"]
    for i in rec["inputs"]:
        L.append(f"| `{i['path']}` | `{i['sha256'][:16]}` |")
    L.append("")
    return "\n".join(L)


def write_receipts(rec: dict[str, Any], out_dir: str | Path, label: str | None = None
                   ) -> tuple[Path, Path]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    pj = out / f"{rec['experiment']}.json"
    pm = out / f"{rec['experiment']}.md"
    pj.write_text(dumps(rec), encoding="utf-8")
    pm.write_text(markdown(rec, label), encoding="utf-8")
    return pj, pm
