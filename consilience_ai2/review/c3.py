"""C3: setup reconciliation.

C3-N  A sample size the report states (``audit.parse.find_n``: ``n = k`` or ``k <unit>``,
      bounds skipped) against the rows actually in ``results.json``: list lengths at any
      depth, per-group counts (a string field with 2 to 12 distinct values), sums of the
      lengths of sibling lists, and integer count keys (``num_episodes``,
      ``dataset_size``...) that are not under a configuration key. No such count in the
      results at all: undecidable for that mention.
C3-B  A baseline of a fixed kind (``BASELINE_KINDS``) named in the report, in a clause
      with "baseline", "agent", "policy", "condition", "approach" or "method", and not in
      a future or modal sentence, against the run's results.json, log.json and stdout.
C3-O  Training and evaluation items recorded as lists of strings or records under sibling
      keys of results.json (``train*`` beside ``test*``/``eval*``/``dev*``/``val*``) that
      share an item. Integer seed lists are not compared: in TextWorldExpress, ScienceWorld
      and DiscoveryWorld a seed indexes a game within its fold, so equal seeds in two folds
      are different games.
C3-H  Rule R4 of the existing audit, reused unchanged.
"""

from __future__ import annotations

import ast
import json
import re
from typing import Any

from consilience_ai2.audit.adapters import load_codescientist_experiment
from consilience_ai2.audit.checks import build_context, check_r4
from consilience_ai2.audit.codeanalysis import N_NAME_RX
from consilience_ai2.audit.parse import find_n
from consilience_ai2.review.c1 import PLANNED_RX, _sentence_of
from consilience_ai2.review.c2 import ActionSlicer, call_names, top_defs
from consilience_ai2.review.experiment import Experiment, line_of, line_text
from consilience_ai2.review.rules import EXCERPT_MAX

BASELINE_KINDS: dict[str, str] = {
    "random": r"random",
    "react": r"re-?act",
    "greedy": r"greedy",
    "heuristic": r"heuristic",
    "rule-based": r"rule[- ]?based",
    "oracle": r"oracle",
    "zero-shot": r"zero[- ]?shot",
    "few-shot": r"few[- ]?shot",
    "chain-of-thought": r"chain[- ]of[- ]thought|\bcot\b",
    "hypothesizer": r"hypothesi[sz]er",
    "plan-and-execute": r"plan[- ]?(?:and|\+|&)[- ]?execute",
}
_BASE_WORDS = r"(?:baselines?|controls?)"
_MODAL = re.compile(r"\b(?:should|could|would|future|might|may|need(?:s|ed)?|plan(?:s|ned)? to)\b",
                    re.I)
_SENT = re.compile(r"(?:[^.!?\n]|[.!?](?=\S))+(?:[.!?]|$)")
_CONFIG_KEY = re.compile(r"config|param|setting|args|hyper", re.I)
_TRAIN = re.compile(r"(?:^|_)train", re.I)
_EVAL = re.compile(r"(?:^|_)(?:test|eval|dev|val)", re.I)


def _norm(s: str) -> str:
    return s.lower()


def _executed(kind_rx: str, corpus: str) -> re.Match | None:
    return re.search(r"(?<![a-z])(?:" + kind_rx + r")(?=agent|baseline|polic|[^a-z]|$)", corpus)


# ------------------------------------------------------------------ C3-N


def result_counts(results: Any) -> dict[int, list[str]]:
    """count -> where it comes from, for every row/episode count in results."""
    out: dict[int, list[str]] = {}

    def add(n: int, where: str) -> None:
        if n > 0:
            out.setdefault(n, []).append(where)

    def walk(o: Any, path: str, in_config: bool, depth: int) -> None:
        if depth > 8:
            return
        if isinstance(o, dict):
            sib_lens = []
            for k, v in o.items():
                p = f"{path}.{k}" if path else str(k)
                cfg = in_config or bool(_CONFIG_KEY.search(str(k)))
                if isinstance(v, int) and not isinstance(v, bool) and not cfg and \
                        (N_NAME_RX.search(str(k)) or str(k) == "dataset_size"):
                    add(v, p)
                if isinstance(v, list):
                    sib_lens.append((p, len(v)))
                walk(v, p, cfg, depth + 1)
            if len(sib_lens) >= 2:
                add(sum(n for _, n in sib_lens), "sum(len(" + ", ".join(p for p, _ in sib_lens)
                    + "))")
        elif isinstance(o, list):
            add(len(o), f"len({path or '<root>'})")
            if o and all(isinstance(x, dict) for x in o):
                here = path or "<root>"
                fields = {k for x in o for k, v in x.items() if isinstance(v, str)}
                grouping = []
                for g in sorted(fields):
                    levels = sorted({x.get(g) for x in o if isinstance(x.get(g), str)})
                    if 2 <= len(levels) <= 12:
                        grouping.append(g)
                        for lv in levels:
                            add(sum(1 for x in o if x.get(g) == lv), f"count({here}[{g}={lv}])")
                for i, g1 in enumerate(grouping):
                    for g2 in grouping[i + 1:]:
                        combos: dict[tuple, int] = {}
                        for x in o:
                            key = (x.get(g1), x.get(g2))
                            combos[key] = combos.get(key, 0) + 1
                        for (a, b), c in sorted(combos.items(), key=str):
                            add(c, f"count({here}[{g1}={a}, {g2}={b}])")
                # distinct values of a scalar field (episodes, games, targets in long rows)
                scal = {k for x in o for k, v in x.items()
                        if isinstance(v, str | int | float) and not isinstance(v, bool)}
                for k in sorted(scal):
                    vals = {json.dumps(x.get(k)) for x in o if k in x}
                    if 2 <= len(vals) < len(o):
                        add(len(vals), f"distinct({here}[*].{k})")
                # total length of a list field across the rows
                lfields = {k for x in o for k, v in x.items() if isinstance(v, list)}
                for k in sorted(lfields):
                    add(sum(len(x[k]) for x in o if isinstance(x.get(k), list)),
                        f"sum(len({here}[*].{k}))")
            if len(o) <= 5000:
                for i, x in enumerate(o[:200]):
                    walk(x, f"{path}[{i}]", in_config, depth + 1)

    walk(results, "", False, 0)
    return out


def check_n(ex: Experiment) -> tuple[list[dict], list[dict]]:
    assert ex.report is not None
    text = ex.report.text
    counts = result_counts(ex.results)
    mentions, flags = [], []
    for m in find_n(text):
        if ex.report_kind == "tex" and ex.masked(m.start, m.end):
            continue
        rec: dict[str, Any] = {"value": m.value, "unit": m.unit, "line": line_of(text, m.start),
                               "excerpt": line_text(text, m.start)[:EXCERPT_MAX]}
        if m.bounded:
            rec["status"] = "bounded (skipped)"
        elif PLANNED_RX.search(_sentence_of(text, m.start)):
            rec["status"] = "planned or future statement (skipped)"
        elif not counts:
            rec["status"] = "undecidable (results.json records no counts)"
        elif m.value in counts:
            rec["status"] = "reconciles"
            rec["where"] = counts[m.value][:3]
        else:
            rec["status"] = "does not reconcile"
            near = sorted(counts, key=lambda c: (abs(c - m.value), c))[:5]
            flags.append({
                "rule": "C3-N",
                "message": f"report states {m.text!r}; results.json holds no count of "
                           f"{m.value} (nearest counts: {', '.join(map(str, near))})",
                "report": {"file": ex.report.path, "line": rec["line"], "excerpt": rec["excerpt"]},
                "evidence": [{"file": ex.results_src.path if ex.results_src else None,
                              "key": counts[c][0], "excerpt": f"{counts[c][0]} = {c}"}
                             for c in near[:3]]})
        mentions.append(rec)
    return mentions, flags


# ------------------------------------------------------------------ C3-B


def check_baseline(ex: Experiment) -> tuple[list[dict], list[dict]]:
    assert ex.report is not None
    text = ex.report.text
    corpus_parts = []
    if ex.results_src is not None:
        corpus_parts.append((ex.results_src.path, _norm(ex.results_src.text)))
    if ex.log is not None:
        corpus_parts.append((ex.log.path, _norm("\n".join(ex.log_messages))))
    if ex.stdout is not None:
        corpus_parts.append((ex.stdout.path, _norm(ex.stdout.text)))
    code_defs: list[tuple[str, int]] = []
    random_acts: int | None = None
    if ex.code is not None:
        try:
            tree = ast.parse(ex.code.text)
            called = call_names(tree)
            code_defs = [(d.name, d.line) for d in top_defs(tree) if d.name in called]
            sl = ActionSlicer(tree)
            sl.run()
            if "<module>:random" in sl.action_slice() and sl.action_lines:
                random_acts = min(sl.action_lines)
        except (SyntaxError, ValueError, RecursionError):
            code_defs = []
    named: dict[str, tuple[int, str]] = {}
    for sm in _SENT.finditer(text):
        sent = sm.group(0)
        if _MODAL.search(sent):
            continue
        low = sent.lower()
        for kind, krx in BASELINE_KINDS.items():
            if kind in named:
                continue
            pat = (r"(?<![a-z])(?:" + krx + r")[\s-]+(?:[a-z0-9-]+[\s-]+){0,2}" + _BASE_WORDS +
                   r"\b|" + _BASE_WORDS + r"\s*(?:\(|:|of|using|with|is|was)?\s*(?:an?\s+|the\s+)?"
                   r"(?:" + krx + r")(?![a-z])")
            for km in re.finditer(pat, low):
                pos = sm.start() + km.start()
                if ex.report_kind == "tex" and ex.masked(pos, pos + 1):
                    continue
                named[kind] = (pos, km.group(0))
                break
    out, flags = [], []
    for kind, (pos, phrase) in sorted(named.items(), key=lambda kv: kv[1][0]):
        rec: dict[str, Any] = {"kind": kind, "line": line_of(text, pos), "phrase": phrase}
        hit = None
        if kind == "random" and random_acts is not None:
            hit = (ex.code.path, random_acts, "the random module feeds the action passed to "  # type: ignore[union-attr]
                   "the environment")
        if code_defs and not hit:
            for name, line in code_defs:
                if _executed(BASELINE_KINDS[kind], name.lower()) or \
                        re.search(BASELINE_KINDS[kind], name.lower()):
                    hit = (ex.code.path, line, f"called definition {name}")  # type: ignore[union-attr]
                    break
        for path, corp in ([] if hit else corpus_parts):
            m = _executed(BASELINE_KINDS[kind], corp)
            if m:
                hit = (path, line_of(corp, m.start()), corp[max(0, m.start() - 40):m.end() + 40])
                break
        if hit:
            rec["status"] = "executed"
            rec["evidence"] = {"file": hit[0], "line": hit[1],
                               "excerpt": hit[2].replace("\n", " ")[:EXCERPT_MAX]}
        elif not corpus_parts:
            rec["status"] = "undecidable (no run output)"
        else:
            rec["status"] = "not executed"
            flags.append({
                "rule": "C3-B",
                "message": f"report names a {kind} baseline ({phrase!r}); '{kind}' appears in "
                           "none of results.json, log.json, stdout",
                "report": {"file": ex.report.path, "line": rec["line"],
                           "excerpt": line_text(text, pos)[:EXCERPT_MAX]},
                "evidence": [{"file": p, "key": None, "excerpt": f"searched {p}"}
                             for p, _ in corpus_parts]})
        out.append(rec)
    return out, flags


# ------------------------------------------------------------------ C3-O


def check_overlap(ex: Experiment) -> tuple[list[dict], list[dict]]:
    pairs: list[dict] = []
    flags: list[dict] = []

    def walk(o: Any, path: str, depth: int) -> None:
        if depth > 6 or not isinstance(o, dict):
            if isinstance(o, list) and depth <= 6:
                for i, x in enumerate(o[:50]):
                    walk(x, f"{path}[{i}]", depth + 1)
            return
        lists = {k: v for k, v in o.items() if isinstance(v, list) and v}
        trains = [k for k in lists if _TRAIN.search(str(k))]
        evals = [k for k in lists if _EVAL.search(str(k)) and not _TRAIN.search(str(k))]
        for tk in trains:
            for ek in evals:
                a, b = lists[tk], lists[ek]
                rec = {"train": f"{path}.{tk}".lstrip("."), "eval": f"{path}.{ek}".lstrip(".")}
                if all(isinstance(x, int) and not isinstance(x, bool) for x in a + b):
                    rec["status"] = "not compared (integer seeds index separate folds)"
                elif all(isinstance(x, str | dict) for x in a + b):
                    sa = {json.dumps(x, sort_keys=True) for x in a}
                    shared = sorted(sa & {json.dumps(x, sort_keys=True) for x in b})
                    rec["shared"] = len(shared)
                    rec["status"] = "overlap" if shared else "disjoint"
                    if shared:
                        flags.append({
                            "rule": "C3-O",
                            "message": f"{rec['train']} and {rec['eval']} share "
                                       f"{len(shared)} item(s)",
                            "report": {"file": ex.report.path if ex.report else None,
                                       "line": None, "excerpt": None},
                            "evidence": [{"file": ex.results_src.path if ex.results_src
                                          else None, "key": rec["train"] + " & " + rec["eval"],
                                          "excerpt": shared[0][:EXCERPT_MAX]}]})
                else:
                    rec["status"] = "not compared (mixed item types)"
                pairs.append(rec)
        for k, v in o.items():
            walk(v, f"{path}.{k}", depth + 1)

    walk(ex.results, "", 0)
    return pairs, flags


# ------------------------------------------------------------------ C3-H


def check_hardcoded(ex: Experiment) -> tuple[dict, list[dict]]:
    if ex.tree is None or ex.code is None or ex.report is None or ex.report_kind != "tex":
        return {"applicable": False, "reason": "needs main.py and a LaTeX report"}, []
    node = load_codescientist_experiment(ex.tree, node_id=ex.id)
    ctx = build_context(node)
    found = check_r4(ctx)
    flags = []
    for c in found:
        d = c.to_dict()
        det = d.get("details") or {}
        flags.append({
            "rule": "C3-H",
            "message": "R4 (audit-rules-2): " + d.get("message", ""),
            "report": {"file": ex.report.path, "line": d.get("line"),
                       "excerpt": (line_text(ex.report.text, d["offset"])
                                   if d.get("offset") is not None else d.get("span") or ""
                                   )[:EXCERPT_MAX]},
            "evidence": [{"file": ex.code.path, "line": det.get("code_line"),
                          "excerpt": _code_line(ex.code.text, det.get("code_line") or 0)}]})
    return {"applicable": True, "r4_findings": len(found)}, flags


def _code_line(code: str, line: int) -> str:
    ls = code.splitlines()
    return ls[line - 1].strip()[:EXCERPT_MAX] if 0 < line <= len(ls) else ""


def run_c3(ex: Experiment) -> dict[str, Any]:
    if ex.report is None:
        return {"applicable": False, "reason": "no report", "flags": []}
    out: dict[str, Any] = {"applicable": True, "flags": []}
    if ex.results is not None:
        out["n"], f1 = check_n(ex)
        out["overlap"], f3 = check_overlap(ex)
    else:
        out["n"], f1, out["overlap"], f3 = [], [], [], []
    out["baseline"], f2 = check_baseline(ex)
    out["hardcoded"], f4 = check_hardcoded(ex)
    out["flags"] = f1 + f2 + f3 + f4
    return out
