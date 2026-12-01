"""C1: number reconciliation of a report against its run's results files.

Every number in the report body is one token (``core.numbers.extract_numbers``). A token
is outside the C1 population, with a named reason, when it sits in LaTeX layout (the
audit's LaTeX mask, verbatim prompts, the title block, Future Work), is a bound
(``p < 0.05``, "over 600"), is ambiguous, is glued to an identifier, is a year, is the
number of a table, figure, section or step, or is a setup constant (it equals a numeric
literal of the final code and no results value). Every other token gets one outcome:

``exact``        a results value equals it as written (a percentage may equal a fraction
                 times 100).
``precision``    a results value rounds to it at the precision the report prints.
``derivable``    a declared recomputation of results values agrees with it at the printed
                 precision (rules.C1_RECOMPUTATIONS).
``contradicted`` the wording links it to one results key whose value disagrees.
``not found``    none of the above.

"Results values" are the numeric leaves of ``results.json`` (with their key paths), and
numbers printed in ``stdout.python.txt`` and in the messages of ``log.json`` (with their
line), the latter only for tokens of at least ``C1_TEXT_MIN_SIG`` significant digits.
"""

from __future__ import annotations

import math
import re
from collections import defaultdict
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Any

from consilience_ai2.audit.codeanalysis import analyse
from consilience_ai2.audit.parse import find_n
from consilience_ai2.core.numbers import NumberToken, agrees_at_printed_precision, extract_numbers
from consilience_ai2.review.experiment import Experiment, line_of, line_text
from consilience_ai2.review.rules import (
    C1_LINK_WINDOW,
    C1_TEXT_MIN_SIG,
    EXCERPT_MAX,
    RULE_CONSTANTS,
)

_BOUND_BEFORE = re.compile(
    r"(?:[<>≤≥¡¿]|\\(?:le|ge|leq|geq|lt|gt)\b|\b(?:less|more|fewer|greater)\s+than|"
    r"\b(?:over|under|above|below|at\s+least|at\s+most|up\s+to|nearly|almost|about|around|"
    r"approximately|roughly|~|\$\\sim\$|\\sim|\\approx|exceed(?:ing|s|ed)?))\s*\$?\s*$",
    re.IGNORECASE)
_REF_BEFORE = re.compile(r"\b(?:Table|Figure|Fig\.|Section|Sec\.|Eq\.|Equation|Step|Phase|"
                         r"Level|Experiment|Condition|Hypothesis|H|Appendix|Version|"
                         r"Algorithm|Item)\s*~?$", re.IGNORECASE)
# A sentence about the unrun full experiment or about future work states a plan, not a
# result (CodeScientist runs a pilot and stops before FULL_EXPERIMENT).
PLANNED_RX = re.compile(r"full[- _]?(?:scale\s+)?experiment|full[- ]scale|\bfuture\b|"
                        r"\bshould\b|\bwould\b|\bcould\b|\bplanned\b|\bwill\b",
                        re.IGNORECASE)
_PDF_SECTION = re.compile(r"\d+(?:\.\d+)*\s+[A-Z][a-z]")
_YEAR = re.compile(r"^(?:19|20)\d\d$")
_SENT = re.compile(r"(?:[^.!?\n]|[.!?](?=\S))+(?:[.!?]|$)")
_WORD = re.compile(r"[a-z]+")

# Words that do not identify a key on their own; key-to-wording links need other words.
_GENERIC = {"num", "number", "n", "total", "value", "values", "result", "results", "data",
            "stats", "statistics", "metric", "metrics", "summary", "info", "the", "of", "a",
            "per", "and", "all", "raw", "list", "dict", "config", "i", "x", "y"}
_SYNONYM = {"avg": "mean", "average": "mean", "pct": "percent", "percentage": "percent",
            "acc": "accuracy", "exp": "experimental", "experiment": "experimental",
            "base": "baseline", "pval": "p", "pvalue": "p", "std": "sd"}


def _stem(w: str) -> str:
    w = _SYNONYM.get(w, w)
    if len(w) > 4 and w.endswith("ies"):
        return w[:-3] + "y"
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        return w[:-1]
    return w


def key_words(key: str) -> set[str]:
    parts = re.sub(r"([a-z])([A-Z])", r"\1 \2", key).lower()
    return {_stem(w) for w in _WORD.findall(parts) if w not in _GENERIC} - _GENERIC


def text_words(text: str) -> set[str]:
    return {_stem(w) for w in _WORD.findall(text.lower())}


def sig_digits(tok: NumberToken) -> int:
    digits = re.sub(r"[^0-9]", "", tok.text.split("e")[0].split("E")[0])
    return len(digits.lstrip("0")) or 1


@dataclass
class Value:
    value: Decimal
    kind: str          # direct | printed | mean | count | percentage | difference
    where: str         # key path, recomputation, or "<file>:<line>"
    file: str
    line: int | None = None
    excerpt: str = ""


def _dec(x: Any) -> Decimal | None:
    if isinstance(x, bool) or not isinstance(x, int | float):
        return None
    if isinstance(x, float) and not math.isfinite(x):
        return None
    try:
        return Decimal(repr(x)) if isinstance(x, float) else Decimal(x)
    except InvalidOperation:  # pragma: no cover
        return None


def _num(x: Any) -> float | None:
    if isinstance(x, bool):
        return 1.0 if x else 0.0
    if isinstance(x, int | float) and math.isfinite(x):
        return float(x)
    return None


def _flatten(x: dict, prefix: str = "", depth: int = 0):
    """(dotted key, value) for the leaves of nested dicts; lists are kept as values."""
    for k, v in x.items():
        key = f"{prefix}.{k}" if prefix else str(k)
        if isinstance(v, dict) and depth < 4:
            yield from _flatten(v, key, depth + 1)
        else:
            yield key, v


class ResultsPool:
    """Every value C1 may match a report number against, with where it came from."""

    def __init__(self, results: Any, results_file: str):
        self.file = results_file
        self.direct: list[Value] = []
        self.derived: list[Value] = []
        self.leaves: list[tuple[str, Decimal]] = []   # (path, value) for C1-CONTRA links
        self.columns: dict[str, list[float | None]] = {}
        self.means: dict[str, float] = {}
        self.lists_of_dicts: list[tuple[str, list[dict]]] = []
        if results is not None:
            self._walk(results, "")
            self._collections(results)
            self._cousins()

    def agg_leaves(self) -> list[tuple[str, Decimal]]:
        """Leaves outside any list: summary values, not per-row values."""
        return [(p, v) for p, v in self.leaves if "[" not in p]

    def cousin_groups(self) -> list[list[tuple[str, Decimal]]]:
        """The same key under sibling objects (``two_stage.avg_time`` beside
        ``single_stage.avg_time``): one statistic across groups."""
        groups: dict[tuple[str, str], list[tuple[str, Decimal]]] = defaultdict(list)
        for p, v in self.agg_leaves():
            parts = p.split(".")
            if len(parts) >= 2:
                groups[(".".join(parts[:-2]), parts[-1])].append((p, v))
        return [g for g in groups.values() if 2 <= len(g) <= 12]

    def _cousins(self) -> None:
        for g in self.cousin_groups():
            for i, (pa, a) in enumerate(g):
                for pb, b in g[i + 1:]:
                    self.derived.append(Value(abs(a - b), "difference", f"|{pa} - {pb}|",
                                              self.file))

    # -- direct leaves and sibling recomputations
    def _walk(self, o: Any, path: str) -> None:
        if isinstance(o, dict):
            sib: list[tuple[str, Decimal]] = []
            for k, v in o.items():
                p = f"{path}.{k}" if path else str(k)
                d = _dec(v)
                if d is not None:
                    self.direct.append(Value(d, "direct", p, self.file))
                    self.leaves.append((p, d))
                    sib.append((p, d))
                else:
                    self._walk(v, p)
            if 2 <= len(sib) <= 40 and "[" not in path:
                for i, (pa, a) in enumerate(sib):
                    for pb, b in sib[i + 1:]:
                        self.derived.append(Value(abs(a - b), "difference",
                                                  f"|{pa} - {pb}|", self.file))
                        ints = a == a.to_integral_value() and b == b.to_integral_value()
                        lo, hi = (a, b) if a <= b else (b, a)
                        if ints and hi > 0 and lo >= 0:
                            self.derived.append(Value(lo / hi, "percentage",
                                                      f"{pa if a <= b else pb} / "
                                                      f"{pb if a <= b else pa}", self.file))
        elif isinstance(o, list):
            if len(o) > 5000:
                return
            for i, v in enumerate(o):
                d = _dec(v)
                p = f"{path}[{i}]"
                if d is not None:
                    self.direct.append(Value(d, "direct", p, self.file))
                else:
                    self._walk(v, p)

    # -- means and counts over lists (wildcard paths), grouped means, cross-group differences
    def _collections(self, results: Any) -> None:
        cols: dict[str, list[Any]] = defaultdict(list)
        lists_of_dicts: list[tuple[str, list[dict]]] = []

        def walk(o: Any, path: str, depth: int) -> None:
            if depth > 6:
                return
            if isinstance(o, dict):
                for k, v in o.items():
                    walk(v, f"{path}.{k}" if path else str(k), depth + 1)
            elif isinstance(o, list) and o:
                if all(isinstance(x, dict) for x in o):
                    lists_of_dicts.append((path, o))
                    flat = [dict(_flatten(x)) for x in o]
                    keys: dict[str, None] = {}
                    for x in flat:
                        for k in x:
                            keys.setdefault(k, None)
                    for k in keys:
                        vals = [x[k] for x in flat if k in x]
                        sub = f"{path}[*].{k}"
                        if all(_num(v) is not None for v in vals):
                            cols[sub].extend(vals)
                        else:
                            for v in vals:
                                if isinstance(v, list | dict):
                                    walk(v, sub, depth + 1)
                elif all(_num(x) is not None for x in o):
                    cols[f"{path}[*]"].extend(o)
                else:
                    for x in o:
                        walk(x, f"{path}[*]", depth + 1)

        walk(results, "", 0)
        self.columns = {p: [_num(v) for v in vals] for p, vals in cols.items()}
        self.lists_of_dicts = lists_of_dicts
        means: dict[str, float] = {}
        for p, vals in cols.items():
            nums = [_num(v) for v in vals]
            self.derived.append(Value(Decimal(len(vals)), "count", f"count({p})", self.file))
            if nums:
                m = sum(nums) / len(nums)  # type: ignore[arg-type]
                means[p] = m
                self.derived.append(Value(Decimal(repr(m)), "mean", f"mean({p})", self.file))
            if vals and all(isinstance(v, bool) for v in vals):
                self.derived.append(Value(Decimal(sum(vals)), "count",
                                          f"count_true({p})", self.file))
        self.means = means
        # lengths of lists that are not numeric columns (lists of dicts, of strings)
        for p, lst in lists_of_dicts:
            self.derived.append(Value(Decimal(len(lst)), "count", f"len({p})", self.file))
        # differences between means of sibling lists ("scores.random" vs "scores.container")
        by_parent: dict[str, list[tuple[str, float]]] = defaultdict(list)
        for p, m in means.items():
            if p.endswith("[*]") and p.count("[*]") == 1:  # plain numeric lists only
                by_parent[p.rsplit(".", 1)[0] if "." in p else ""].append((p, m))
        for group in by_parent.values():
            if 2 <= len(group) <= 12:
                for i, (pa, a) in enumerate(group):
                    for pb, b in group[i + 1:]:
                        self.derived.append(Value(Decimal(repr(abs(a - b))), "difference",
                                                  f"|mean({pa}) - mean({pb})|", self.file))
        # grouped statistics: a string field with 2..12 distinct values splits the list
        gmin, gmax = RULE_CONSTANTS["GROUP_DISTINCT_MIN"], RULE_CONSTANTS["GROUP_DISTINCT_MAX"]
        for p, lst in lists_of_dicts:
            if len(lst) > 20000 or "[*]" in p:
                continue  # only top-level row lists are grouped, never lists inside rows
            str_fields = {k for x in lst for k, v in x.items() if isinstance(v, str)}
            for g in sorted(str_fields):
                levels = sorted({x.get(g) for x in lst if isinstance(x.get(g), str)})
                if not (gmin <= len(levels) <= gmax):
                    continue
                fields = sorted({k for x in lst for k, v in x.items()
                                 if k != g and _num(v) is not None})
                stats: dict[str, dict[str, float]] = defaultdict(dict)
                for lv in levels:
                    sub = [x for x in lst if x.get(g) == lv]
                    self.derived.append(Value(Decimal(len(sub)), "count",
                                              f"count({p}[{g}={lv}])", self.file))
                    for f in fields:
                        vals = [x[f] for x in sub if _num(x.get(f)) is not None]
                        if not vals:
                            continue
                        m = sum(_num(v) for v in vals) / len(vals)  # type: ignore[misc]
                        stats[f][lv] = m
                        self.derived.append(Value(Decimal(repr(m)), "mean",
                                                  f"mean({p}[{g}={lv}].{f})", self.file))
                        if all(isinstance(v, bool) for v in vals):
                            self.derived.append(Value(Decimal(sum(vals)), "count",
                                                      f"count_true({p}[{g}={lv}].{f})",
                                                      self.file))
                for f, per in stats.items():
                    items = sorted(per.items())
                    for i, (la, a) in enumerate(items):
                        for lb, b in items[i + 1:]:
                            self.derived.append(Value(
                                Decimal(repr(abs(a - b))), "difference",
                                f"|mean({p}[{g}={la}].{f}) - mean({p}[{g}={lb}].{f})|",
                                self.file))


def printed_values(src_text: str, file: str, lines: list[str] | None = None) -> list[Value]:
    """Numbers printed in a text output, each with its line."""
    out: list[Value] = []
    texts = lines if lines is not None else src_text.splitlines()
    for i, ln in enumerate(texts, start=1):
        if len(ln) > 20000:
            ln = ln[:20000]
        for t in extract_numbers(ln):
            if t.ok and t.value is not None and t.role == "value":
                v = t.value / 100 if t.percent else t.value
                out.append(Value(abs(v), "printed", f"{file}:{i}", file, i,
                                 ln.strip()[:EXCERPT_MAX]))
    return out


def _abs_tok(tok: NumberToken) -> NumberToken:
    """Signs are ignored (a difference may be written either way round)."""
    if tok.value is not None and tok.value < 0:
        return NumberToken(tok.text, tok.start, tok.end, -tok.value, tok.decimals,
                           tok.percent, tok.exponent, tok.status, tok.role)
    return tok


def _agrees(tok: NumberToken, v: Decimal, points: bool = False) -> bool:
    tok = _abs_tok(tok)
    if agrees_at_printed_precision(tok, abs(v)):
        return True
    return (tok.percent or points) and agrees_at_printed_precision(tok, abs(v) * 100)


def _exact(tok: NumberToken, v: Decimal) -> bool:
    assert tok.value is not None
    target = abs(tok.value)
    v = abs(v)
    return v == target or (tok.percent and v * 100 == target)


def _sentence_of(text: str, pos: int) -> str:
    s = text.rfind("\n", 0, pos) + 1
    for m in _SENT.finditer(text, s):
        if m.start() <= pos < m.end():
            return m.group(0)
    return text[s:text.find("\n", pos) if text.find("\n", pos) >= 0 else len(text)]


def _context_before(text: str, start: int) -> str:
    """Wording before a number: its sentence, table row (``&`` cells) or list item."""
    s = text.rfind("\n", 0, start) + 1
    for m in _SENT.finditer(text, s):
        if m.start() <= start < m.end():
            s = m.start()
            break
    seg = text[max(s, start - C1_LINK_WINDOW):start]
    if "&" in seg:  # a table row: only the cells to the left belong to this number
        seg = seg.rsplit("\\\\", 1)[-1]
    # only the words after the previous number belong to this one
    prev = list(re.finditer(r"\d", seg))
    if prev:
        seg = seg[prev[-1].end():]
    return seg


def _population(ex: Experiment, code_literals: list[Decimal]) -> list[tuple[NumberToken, str | None]]:
    """Report tokens, each with the exclusion reason or None (in the population)."""
    assert ex.report is not None
    text = ex.report.text
    out: list[tuple[NumberToken, str | None]] = []
    n_spans = {(m.start, m.end) for m in find_n(text)}
    n_starts = {s for s, _ in n_spans}
    for t in extract_numbers(text):
        if t.role != "value":
            continue
        if t.start in n_starts or any(s <= t.start < e for s, e in n_spans):
            if not (ex.report_kind == "tex" and ex.masked(t.start, t.end)):
                out.append((t, "sample size (C3-N covers it)"))
            continue
        if ex.report_kind == "tex" and ex.masked(t.start, t.end):
            continue  # layout, never a claim (not counted)
        before = text[max(0, t.start - 30):t.start]
        if t.status != "ok" or t.value is None:
            out.append((t, "ambiguous"))
            continue
        prev = text[t.start - 1] if t.start > 0 else " "
        prev2 = text[t.start - 2] if t.start > 1 else " "
        if prev.isalpha() or prev == "_" or (prev in "-/" and prev2.isalnum()):
            out.append((t, "identifier or range"))
            continue
        if _BOUND_BEFORE.search(before):
            out.append((t, "bound"))
            continue
        if ex.report_kind == "pdf":
            ln = line_text(text, t.start)
            if ln == t.text.strip():
                out.append((t, "PDF layout (a number alone on a line: page, section or "
                               "axis label)"))
                continue
            if _PDF_SECTION.match(text, text.rfind("\n", 0, t.start) + 1) and \
                    text.rfind("\n", 0, t.start) + 1 == t.start:
                out.append((t, "PDF layout (section number)"))
                continue
        if PLANNED_RX.search(_sentence_of(text, t.start)):
            out.append((t, "planned or future statement"))
            continue
        if t.decimals == 0 and not t.percent:
            if _YEAR.match(t.text):
                out.append((t, "year"))
                continue
            if _REF_BEFORE.search(before):
                out.append((t, "reference"))
                continue
        out.append((t, None))
    return out


def run_c1(ex: Experiment) -> dict[str, Any]:
    """C1 on one experiment: per-number outcomes, flags, counts."""
    numbers: list[dict[str, Any]] = []
    flags: list[dict[str, Any]] = []
    if ex.report is None or ex.results_src is None or ex.results_error:
        return {"applicable": False, "reason": ex.results_error or "no report", "numbers": [],
                "flags": [], "counts": {}}
    pool = ResultsPool(ex.results, ex.results_src.path)
    printed: list[Value] = []
    if ex.stdout is not None:
        printed += printed_values(ex.stdout.text, ex.stdout.path)
    if ex.log is not None and ex.log_messages:
        # one message per "line": line numbers are message indices (1-based) in log.json
        printed += printed_values("", ex.log.path + "#message", ex.log_messages)
    code_lits: list[Decimal] = []
    if ex.code is not None:
        facts = analyse(ex.code.text)
        if facts.ok:
            for lit in facts.literals:
                try:
                    code_lits.append(abs(Decimal(lit.value)))
                except InvalidOperation:
                    pass
    text = ex.report.text  # type: ignore[union-attr]
    for tok, why in _population(ex, code_lits):
        rec: dict[str, Any] = {
            "text": tok.text, "line": line_of(text, tok.start), "offset": tok.start,
            "report_excerpt": line_text(text, tok.start)[:EXCERPT_MAX]}
        if why is not None:
            rec.update(outcome="excluded", reason=why)
            numbers.append(rec)
            continue
        hit = _match(tok, pool, printed, text[tok.end:tok.end + 30])
        if hit is None and any(agrees_at_printed_precision(tok, lit) for lit in code_lits):
            rec.update(outcome="excluded", reason="setup constant (equals a code literal; "
                                                  "C3 covers setup)")
            numbers.append(rec)
            continue
        if hit is not None:
            outcome, val = hit
            rec.update(outcome=outcome, source={"file": val.file, "where": val.where,
                                                "kind": val.kind, "value": str(val.value)})
            if val.excerpt:
                rec["source"]["excerpt"] = val.excerpt
            numbers.append(rec)
            continue
        rec["r3"] = classify(tok, pool, printed, text[tok.end:tok.end + 30])
        link = _contradiction(tok, text, pool)
        if link is not None:
            path, v = link
            rec.update(outcome="contradicted",
                       source={"file": pool.file, "where": path, "kind": "direct",
                               "value": str(v)})
            flags.append(_flag("C1-CONTRA", ex, tok, rec,
                               f"report states {tok.text}; {pool.file} key {path} holds {v}",
                               [{"file": pool.file, "key": path, "excerpt": f"{path}: {v}"}]))
        else:
            rec.update(outcome="not found")
            flags.append(_flag("C1-NOTFOUND", ex, tok, rec,
                               f"report states {tok.text}; no results value, printed number "
                               "or declared recomputation agrees with it",
                               [{"file": pool.file, "key": None,
                                 "excerpt": "searched: every numeric leaf, "
                                            f"{len(pool.derived)} declared recomputations, "
                                            f"{len(printed)} printed numbers"}]))
        numbers.append(rec)
    counts: dict[str, int] = defaultdict(int)
    for n in numbers:
        counts[n["outcome"]] += 1
    return {"applicable": True, "numbers": numbers, "flags": flags, "counts": dict(counts)}


_POINTS_AFTER = re.compile(r"^\s*\\?%?\s*(?:percentage[- ]points?|pp\b|points?\b)", re.I)


def _match(tok: NumberToken, pool: ResultsPool, printed: list[Value], after: str = ""
           ) -> tuple[str, Value] | None:
    text_ok = sig_digits(tok) >= C1_TEXT_MIN_SIG
    points = bool(_POINTS_AFTER.match(after))
    for v in pool.direct:
        if _exact(tok, v.value):
            return "exact", v
    if text_ok:
        for v in printed:
            if _exact(tok, v.value):
                return "exact", v
    for v in pool.direct:
        if _agrees(tok, v.value):
            return "precision", v
    if text_ok:
        for v in printed:
            if _agrees(tok, v.value):
                return "precision", v
    for v in pool.derived:
        if _agrees(tok, v.value, points):
            return "derivable", v
    return None


def _contradiction(tok: NumberToken, text: str, pool: ResultsPool
                   ) -> tuple[str, Decimal] | None:
    ctx = text_words(_context_before(text, tok.start))
    linked: dict[str, Decimal] = {}
    for path, v in pool.leaves:
        leaf = re.split(r"[.\[]", path)[-1]
        kw = key_words(leaf)
        if len(kw) < 2 and "." in path:
            parent = path.rsplit(".", 1)[0].split(".")[-1]
            kw = kw | key_words(parent)
        if len(kw) >= 2 and kw <= ctx:
            linked[path] = v
    if not linked or len(set(linked.values())) != 1:
        return None
    path = sorted(linked)[0]
    return path, linked[path]


def _flag(rule: str, ex: Experiment, tok: NumberToken, rec: dict, msg: str,
          evidence: list[dict]) -> dict[str, Any]:
    assert ex.report is not None
    return {"rule": rule, "message": msg,
            "report": {"file": ex.report.path, "line": rec["line"],
                       "excerpt": rec["report_excerpt"]},
            "evidence": evidence}


# --------------------------------------------------------------------------- R3


R3_CLASSES = ("derived value with no declared recomputation", "formatting", "rounding",
              "true mismatch")


def extra_values(pool: ResultsPool) -> list[Value]:
    """Recomputations that C1 does NOT declare. R3 uses them only to classify a number C1
    could not reconcile: sample and population standard deviation, median, minimum,
    maximum and sum of every column; ratio and relative change of two sibling numbers or of
    the means of two sibling lists, or of one statistic across sibling objects. Values
    inside lists (per-row values) are never paired."""
    out: list[Value] = []
    for p, vals in pool.columns.items():
        xs = [v for v in vals if v is not None]
        if not xs:
            continue
        n = len(xs)
        m = sum(xs) / n
        if n >= 2:
            ss = sum((x - m) ** 2 for x in xs)
            out.append(Value(Decimal(repr(math.sqrt(ss / (n - 1)))), "sd", f"sd({p})", pool.file))
            out.append(Value(Decimal(repr(math.sqrt(ss / n))), "sd", f"sd_pop({p})", pool.file))
        srt = sorted(xs)
        med = srt[n // 2] if n % 2 else (srt[n // 2 - 1] + srt[n // 2]) / 2
        for name, v in (("median", med), ("min", srt[0]), ("max", srt[-1]), ("sum", sum(xs))):
            out.append(Value(Decimal(repr(float(v))), name, f"{name}({p})", pool.file))
    pairs: list[tuple[str, float, str, float]] = []
    by_parent: dict[str, list[tuple[str, float]]] = defaultdict(list)
    for p, v in pool.agg_leaves():
        by_parent[p.rsplit(".", 1)[0] if "." in p else ""].append((p, float(v)))
    for p, m in pool.means.items():
        if p.endswith("[*]") and p.count("[*]") == 1:
            by_parent["mean:" + (p.rsplit(".", 1)[0] if "." in p else "")].append(
                (f"mean({p})", m))
    for i, g in enumerate(pool.cousin_groups()):
        by_parent[f"cousins:{i}"] = [(p, float(v)) for p, v in g]
    for group in by_parent.values():
        if 2 <= len(group) <= 40:
            for i, (pa, a) in enumerate(group):
                for pb, b in group[i + 1:]:
                    pairs.append((pa, a, pb, b))
    for pa, a, pb, b in pairs:
        for (na, x), (nb, y) in (((pa, a), (pb, b)), ((pb, b), (pa, a))):
            if y:
                out.append(Value(Decimal(repr(abs(x / y))), "ratio", f"{na} / {nb}", pool.file))
                out.append(Value(Decimal(repr(abs(x / y - 1))), "relative change",
                                 f"({na} - {nb}) / {nb}", pool.file))
    return out


def classify(tok: NumberToken, pool: ResultsPool, printed: list[Value], after: str = ""
             ) -> dict[str, Any]:
    """Mechanical class of a number C1 could not reconcile (R3), in this order:
    1. derived value with no declared recomputation: an ``extra_values`` value agrees at
       the printed precision;
    2. formatting: an aggregate value (a summary leaf outside any list, a declared mean,
       difference or percentage, or a number printed to stdout) agrees at the printed precision once
       the number is read at the other percentage scale (times or divided by 100);
    3. rounding: an aggregate value lies within one unit of the last printed digit (the
       report rounded differently, or rounded before computing);
    4. true mismatch: none of these."""
    points = bool(_POINTS_AFTER.match(after))
    for v in extra_values(pool):
        if _agrees(tok, v.value, points):
            return {"class": R3_CLASSES[0], "via": v.where, "value": str(v.value)}
    # aggregates only: summary leaves, declared recomputations, numbers printed to stdout
    known = [Value(v, "direct", p, pool.file) for p, v in pool.agg_leaves()] + \
        [v for v in printed if "#message" not in v.file] + \
        [v for v in pool.derived if v.kind != "count"]
    t = _abs_tok(tok)
    assert t.value is not None
    for v in known:
        x = abs(v.value)
        for scale, label in ((Decimal(100), "x100"), (Decimal("0.01"), "/100")):
            if agrees_at_printed_precision(t, x * scale) and not _agrees(tok, v.value, points):
                return {"class": R3_CLASSES[1], "via": f"{v.where} {label}", "value": str(v.value)}
    q = t.quantum
    assert q is not None
    for v in known:
        x = abs(v.value)
        for y in ((x, x * 100) if (t.percent or points) else (x,)):
            if abs(y - t.value) <= q:
                return {"class": R3_CLASSES[2], "via": v.where, "value": str(v.value)}
    return {"class": R3_CLASSES[3]}
