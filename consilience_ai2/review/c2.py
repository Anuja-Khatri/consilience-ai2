"""C2: component usage. Each component the structured plan names is checked against the
final code and the run's own output.

Components come from ``plan.Plan`` (structured plan fields only):

- ``codeblock``: a library codeblock (``codeblock_names_to_use``). ``CODEBLOCKS`` below
  fixes, for each known codeblock, the identifiers that show the code calls it and the
  runtime trace it leaves. C2-CB fires when the code calls it, a trace is defined, and the
  trace is absent.
- ``idea`` and ``build``: what the experiment tests (the idea's name, and required
  resources marked ``where: build``). They are located in the final code by name: a
  top-level function or class whose name shares a content word stem with the component
  name (``STOP_WORDS`` removed). A component with no located code is ``not located``
  (lexical matching cannot decide it; no flag).

  C2-LOG fires when located code writes fixed log or print text (a constant fragment of at
  least ``LOG_TEMPLATE_MIN_CHARS`` characters in a ``logMessage``, logging or ``print``
  call) and no fragment appears in ``log.json`` messages or ``stdout.python.txt``.

  C2-ACT fires in an agent experiment (the code calls ``step``, ``performAgentAction`` or
  ``take_action`` on an environment) whose report states a task-performance result, when
  no located code of any tested component is in the backward slice of the action
  arguments. The slice is the audit's R5 slicer (flow-insensitive and over-approximate),
  started from the action arguments instead of every output: a component outside it
  reaches the agent's actions on no path the analysis can see.
"""

from __future__ import annotations

import ast
import builtins
import re
from dataclasses import dataclass
from typing import Any

from consilience_ai2.audit.codeanalysis import _call_name, _is_sink, _mutated_params, _Slicer
from consilience_ai2.review.experiment import Experiment, line_of
from consilience_ai2.review.plan import Plan
from consilience_ai2.review.rules import EXCERPT_MAX, RULE_CONSTANTS

# codeblock name -> (identifiers that show a call, runtime trace id or None)
CODEBLOCKS: dict[str, tuple[tuple[str, ...], str | None]] = {
    "Logger/Debugging": (("Logger",), "log_json"),
    "LLM example through proxy server": (("llm_response", "llm_get_embedding"), "llm_proxy"),
    "Non-parametric Bootstrap Resampling": (("bootstrap_resampling",), "bootstrap_output"),
    "DOT Graphviz Graph": (("run_dot_graphviz",), "dot_files"),
    "MatPlotLib Line Plot": (("matplotlib", "pyplot", "plt", "savefig"), None),
    "TextWorldExpress API Example": (("TextWorldExpressEnv", "textworld_express"), None),
    "ScienceWorld API Example": (("ScienceWorldEnv", "scienceworld"), None),
    "DiscoveryWorld API Example": (("DiscoveryWorldAPI", "discoveryworld"), None),
    "DiscoveryWorld Knowledge Scorer Script": (("KnowledgeScorer", "evaluateKnowledge"), None),
    "ConceptNet Knowledge Base": (("ConceptNet",), None),
    "WordNet with NLTK (Comprehensive Guide)": (("wordnet",), None),
    "ReAct Agent Example": ((), None),
}
TRACE_TEXT = {
    "log_json": "log.json holds at least one message",
    "llm_proxy": "the LLM proxy usage file records at least one request",
    "bootstrap_output": "results.json, stdout or log.json contains 'p_value' or 'num_resamples'",
    "dot_files": "to_save/ holds at least one .dot file",
    "figure_files": "to_save/ holds a .pdf, .png, .jpg or .svg file with no .dot of the same name",
}

STOP_WORDS = {
    "llm", "llms", "agent", "agents", "simple", "basic", "based", "model", "models",
    "experiment", "experiments", "using", "use", "with", "the", "a", "an", "of", "for",
    "and", "to", "in", "on", "via", "game", "games", "text", "world", "cooking",
    "environment", "env", "task", "tasks", "copy", "module", "system", "new", "modified",
    "analysis", "evaluation", "gpt", "interface", "baseline", "approach", "method",
    "data", "test", "testing", "run", "main", "get", "set", "make", "create", "build",
    "builder", "class", "function", "helper", "utils", "util", "simulation", "simulator",
}
_SUFFIXES = ("ication", "ations", "ation", "ings", "ing", "ers", "er", "ed", "ies", "es",
             "s", "y", "e")
ACTION_ATTRS = {"step", "performAgentAction", "take_action"}
_NOT_ENV = re.compile(r"optim|schedul|^opt$|^lr$", re.I)
PERF_RX = re.compile(r"\b(?:scores?|success(?:es|ful)?|rewards?|performance|completion rates?)\b",
                     re.I)


def stem(w: str) -> str:
    w = w.lower()
    for suf in _SUFFIXES:
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def name_stems(name: str) -> set[str]:
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    words = re.findall(r"[A-Za-z]+", s)
    return {stem(w) for w in words if w.lower() not in STOP_WORDS and len(w) > 2}


@dataclass
class Def:
    name: str
    line: int
    kind: str
    node: ast.AST


def top_defs(tree: ast.Module) -> list[Def]:
    out = []
    for st in tree.body:
        if isinstance(st, ast.FunctionDef | ast.AsyncFunctionDef):
            out.append(Def(st.name, st.lineno, "function", st))
        elif isinstance(st, ast.ClassDef):
            out.append(Def(st.name, st.lineno, "class", st))
    return out


def identifiers(tree: ast.AST) -> set[str]:
    out: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Name):
            out.add(n.id)
        elif isinstance(n, ast.Attribute):
            out.add(n.attr)
        elif isinstance(n, ast.alias):
            out.update(n.name.split("."))
            if n.asname:
                out.add(n.asname)
        elif isinstance(n, ast.ImportFrom) and n.module:
            out.update(n.module.split("."))
    return out


def call_names(tree: ast.AST) -> set[str]:
    """Names of every function, method or class that is called (``f()``, ``x.f()``)."""
    out: set[str] = set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            nm, at = _call_name(n.func)
            out.update(x for x in (nm, at) if x)
    return out


_LOG_ATTRS = {"logMessage", "info", "debug", "warning", "warn", "error", "critical", "print"}


def log_templates(node: ast.AST) -> list[tuple[str, int]]:
    """Fixed text fragments of log/print calls inside ``node``, with their line."""
    minlen = RULE_CONSTANTS["LOG_TEMPLATE_MIN_CHARS"]
    out: list[tuple[str, int]] = []
    for n in ast.walk(node):
        if not isinstance(n, ast.Call):
            continue
        nm, at = _call_name(n.func)
        if not ((nm == "print" and at is None) or (at in _LOG_ATTRS)):
            continue
        args = list(n.args)
        if at == "logMessage" and len(args) >= 2:
            args = args[1:]
        for a in args[:1]:
            parts: list[str] = []
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                parts = [a.value]
            elif isinstance(a, ast.JoinedStr):
                parts = [v.value for v in a.values
                         if isinstance(v, ast.Constant) and isinstance(v.value, str)]
            frags = [p.strip() for p in parts]
            frags = [f for f in frags if len(f) >= minlen and re.search(r"[A-Za-z]{3}", f)]
            if frags:
                out.append((max(frags, key=len), n.lineno))
    return out


class ActionSlicer(_Slicer):
    """The R5 slicer with one more record: the reads of every action passed to an
    environment (``env.step(a)``, ``api.performAgentAction(...)``, ``sim.take_action(a)``)."""

    def __init__(self, tree: ast.Module):
        super().__init__(tree)
        self.action_reads: set[str] = set()
        self.action_lines: list[int] = []
        # Names that a call cannot turn into a data carrier: builtins and imported
        # modules (a call through ``json`` or ``np`` does not store its arguments in the
        # module). ``random`` keeps its edges: its generator state is real state.
        assigned = {n.id for st in tree.body for n in ast.walk(st)
                    if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
        modules = {(a.asname or a.name).split(".")[0] for st in ast.walk(tree)
                   if isinstance(st, ast.Import) for a in st.names}
        self.inert = ((set(dir(builtins)) - assigned) | modules) - {"random"}

        # methods of user classes: which parameters each may mutate (as R5 does for
        # top-level functions); a call ``x.m(a)`` then changes ``x`` and only those args
        self.method_mut: dict[str, list[tuple[str, list[str], set[str]]]] = {}
        for st in tree.body:
            if isinstance(st, ast.ClassDef):
                for b in st.body:
                    if isinstance(b, ast.FunctionDef | ast.AsyncFunctionDef):
                        params, mut = _mutated_params(b)
                        self.method_mut.setdefault(b.name, []).append(
                            (st.name, params[1:], set(mut)))

    def edge(self, target: str, sources: set[str]) -> None:  # type: ignore[override]
        if target.startswith("<module>:") and target[9:] in self.inert:
            return
        super().edge(target, sources)

    def call_effects(self, call, scope, local, ctrl, owner):  # type: ignore[override]
        nm, at = _call_name(call.func)
        if at in ACTION_ATTRS and isinstance(call.func, ast.Attribute):
            recv = self.base(call.func.value) or ""
            if not _NOT_ENV.search(recv) and (call.args or call.keywords):
                r: set[str] = set(ctrl)
                for a in list(call.args) + [k.value for k in call.keywords]:
                    r |= self.reads(a, scope, local)
                self.action_reads |= r
                self.action_lines.append(call.lineno)
        if at in self.method_mut and isinstance(call.func, ast.Attribute) and \
                nm not in self.components:
            self._method_call(call, at, scope, local, ctrl, owner)
            return
        super().call_effects(call, scope, local, ctrl, owner)

    def _method_call(self, call, at, scope, local, ctrl, owner) -> None:
        if _is_sink(call):
            self.sink_reads |= self.reads(call, scope, local) | ctrl
            if owner:
                self.contains_sink.add(owner)
        allr = self.reads(call, scope, local) | ctrl
        targets: set[str] = set()
        b = self.base(call.func.value)
        if b:
            targets.add(self.q(scope, local, b))
        for cls, params, mut in self.method_mut[at]:
            self.edge("param:" + cls, allr)
            for i, a in enumerate(call.args):
                if isinstance(a, ast.Starred) or i >= len(params) or params[i] in mut:
                    ab = self.base(a)
                    if ab:
                        targets.add(self.q(scope, local, ab))
            for k in call.keywords:
                if k.arg is None or k.arg in mut or k.arg not in params:
                    kb = self.base(k.value)
                    if kb:
                        targets.add(self.q(scope, local, kb))
        for t in targets:
            if not t.startswith("def:"):
                self.edge(t, allr)

    def action_slice(self) -> set[str]:
        seen: set[str] = set()
        stack = list(self.action_reads)
        while stack:
            n = stack.pop()
            if n in seen:
                continue
            seen.add(n)
            stack.extend(self.edges.get(n, ()))
        return seen


def _trace(ex: Experiment, trace: str) -> tuple[bool | None, str]:
    """(present, receipt text). None when the trace cannot be read."""
    if trace == "log_json":
        if ex.log is None:
            return False, "no log.json in the final run"
        return bool(ex.log_messages), f"log.json holds {len(ex.log_messages)} messages"
    if trace == "llm_proxy":
        if ex.llm_usage_src is None or not isinstance(ex.llm_usage, dict):
            return None, "no readable LLM proxy usage file"
        usage = ex.llm_usage.get("usage") or {}
        req = sum(int(v.get("number_of_requests") or 0) for v in usage.values()
                  if isinstance(v, dict))
        return req > 0, f"{ex.llm_usage_src.path}: number_of_requests total {req}"
    if trace == "bootstrap_output":
        texts = [(ex.results_src.path if ex.results_src else None,
                  ex.results_src.text if ex.results_src else ""),
                 (ex.stdout.path if ex.stdout else None, ex.stdout.text if ex.stdout else ""),
                 (ex.log.path if ex.log else None, ex.log.text if ex.log else "")]
        for path, t in texts:
            m = re.search(r"p_value|num_resamples", t)
            if m and path:
                return True, f"{path} line {line_of(t, m.start())}: '{m.group(0)}'"
        return False, "no 'p_value' or 'num_resamples' in results.json, stdout or log.json"
    if trace == "dot_files":
        dots = [f for f in ex.saved_files if f.endswith(".dot")]
        return bool(dots), f"to_save/ holds {len(dots)} .dot files"
    if trace == "figure_files":
        stems = {f.rsplit(".", 1)[0] for f in ex.saved_files if f.endswith(".dot")}
        figs = [f for f in ex.saved_files if f.rsplit(".", 1)[-1].lower() in
                ("pdf", "png", "jpg", "jpeg", "svg") and f.rsplit(".", 1)[0] not in stems]
        return bool(figs), f"to_save/ holds {len(figs)} figure files"
    return None, "no trace defined"


def run_c2(ex: Experiment, plan: Plan | None) -> dict[str, Any]:
    flags: list[dict[str, Any]] = []
    comps: list[dict[str, Any]] = []
    if plan is None:
        return {"applicable": False, "reason": "no structured plan record for this directory",
                "components": [], "flags": []}
    if ex.code is None:
        return {"applicable": False, "reason": "no main.py in the final run",
                "components": [], "flags": []}
    try:
        tree = ast.parse(ex.code.text)
    except (SyntaxError, ValueError) as exc:
        return {"applicable": False, "reason": f"main.py does not parse: {exc}",
                "components": [], "flags": []}
    ids = identifiers(tree)
    calls = call_names(tree)
    defs = top_defs(tree)
    log_corpus = "\n".join(ex.log_messages) + "\n" + (ex.stdout.text if ex.stdout else "")
    report_excerpt = {"file": ex.report.path if ex.report else None, "line": None,
                      "excerpt": None}

    # codeblocks
    for comp in plan.components:
        if comp.kind != "codeblock":
            continue
        api, trace = CODEBLOCKS.get(comp.name, ((), None))
        rec: dict[str, Any] = {"name": comp.name, "kind": comp.kind, "plan_source": comp.source}
        if comp.name not in CODEBLOCKS:
            rec["status"] = "unknown codeblock (not in the v1.0 table)"
            comps.append(rec)
            continue
        called = sorted(set(api) & (calls if trace else ids))
        rec["called_in_code"] = bool(called) if api else None
        rec["identifiers"] = called
        if trace is None or not api:
            rec["status"] = ("called in code; no runtime trace defined" if called else
                             "not called in code" if api else "no identifiers defined")
            comps.append(rec)
            continue
        present, why = _trace(ex, trace)
        rec["trace"] = {"rule": TRACE_TEXT[trace], "present": present, "receipt": why}
        if not called:
            rec["status"] = "not called in code"
        elif present is None:
            rec["status"] = "called in code; trace unreadable"
        elif present:
            rec["status"] = "called in code; runtime trace present"
        else:
            rec["status"] = "called in code; runtime trace absent"
            line = _first_line(tree, set(called))
            flags.append({
                "rule": "C2-CB",
                "message": f"plan names codeblock '{comp.name}'; main.py calls "
                           f"{', '.join(called)} (line {line}); {TRACE_TEXT[trace]} is false",
                "report": report_excerpt,
                "evidence": [{"file": plan_file(comp.source), "key": comp.source,
                              "excerpt": comp.name},
                             {"file": ex.code.path, "line": line,
                              "excerpt": _code_line(ex.code.text, line)},
                             {"file": ex.final + "/modal-output" if ex.final else None,
                              "key": trace, "excerpt": why}]})
        comps.append(rec)

    # tested components: idea and build
    tested = [c for c in plan.components if c.kind in ("idea", "build")]
    located_all: list[Def] = []
    for comp in tested:
        st = name_stems(comp.name.replace("-", " "))
        rec = {"name": comp.name, "kind": comp.kind, "plan_source": comp.source,
               "stems": sorted(st)}
        loc = [d for d in defs if name_stems(d.name) & st]
        rec["located"] = [{"name": d.name, "line": d.line, "kind": d.kind} for d in loc]
        if not loc:
            rec["status"] = "not located (no top-level definition shares a name stem)"
            comps.append(rec)
            continue
        located_all.extend(d for d in loc if d not in located_all)
        tpl = [(t, ln) for d in loc for t, ln in log_templates(d.node)]
        rec["log_templates"] = len(tpl)
        if not tpl:
            rec["status"] = "located; writes no fixed log text (runtime not traceable)"
        else:
            hits = [(t, ln) for t, ln in tpl if t in log_corpus]
            if hits:
                t, ln = hits[0]
                rec["status"] = "located; logs show it invoked"
                rec["log_receipt"] = _log_receipt(ex, t)
            else:
                rec["status"] = "located; logs never show it invoked"
                t, ln = tpl[0]
                flags.append({
                    "rule": "C2-LOG",
                    "message": f"plan component '{comp.name}' is located in main.py "
                               f"({', '.join(d.name for d in loc)}); none of its "
                               f"{len(tpl)} fixed log texts appears in log.json or stdout",
                    "report": report_excerpt,
                    "evidence": [{"file": plan_file(comp.source), "key": comp.source,
                                  "excerpt": comp.name},
                                 {"file": ex.code.path, "line": ln,
                                  "excerpt": _code_line(ex.code.text, ln)},
                                 {"file": ex.log.path if ex.log else None, "key": None,
                                  "excerpt": f"searched {len(ex.log_messages)} log messages "
                                             "and stdout for: " + t[:120]}]})
        comps.append(rec)

    # C2-ACT
    act: dict[str, Any] = {"applicable": False}
    perf = None
    if ex.report is not None:
        for m in PERF_RX.finditer(ex.report.text):
            if not ex.masked(m.start(), m.end()) or ex.report_kind != "tex":
                perf = m
                break
    sl = ActionSlicer(tree)
    try:
        sl.run()
    except RecursionError:  # pragma: no cover
        sl.dynamic = True
    if not sl.action_reads:
        act["reason"] = "no action passed to an environment step call"
    elif perf is None:
        act["reason"] = "report states no task-performance result"
    elif not located_all:
        act["reason"] = "no tested component located in the code"
    elif sl.dynamic:
        act["reason"] = "code uses eval/exec/globals/setattr/dynamic getattr"
    else:
        reached = sl.action_slice()
        used = [d.name for d in located_all if "def:" + d.name in reached]
        act = {"applicable": True, "action_lines": sorted(set(sl.action_lines)),
               "located": [d.name for d in located_all], "reach_action": used}
        if not used:
            assert ex.report is not None
            ln = line_of(ex.report.text, perf.start())
            al = sorted(set(sl.action_lines))[0]
            flags.append({
                "rule": "C2-ACT",
                "message": "report states a task-performance result; no located code of the "
                           f"tested components ({', '.join(d.name for d in located_all)}) "
                           "is in the data-flow slice of the actions passed to the "
                           f"environment (step calls at main.py lines "
                           f"{', '.join(map(str, sorted(set(sl.action_lines))))})",
                "report": {"file": ex.report.path, "line": ln,
                           "excerpt": _line(ex.report.text, perf.start())},
                "evidence": [{"file": ex.code.path, "line": al,
                              "excerpt": _code_line(ex.code.text, al)}] +
                            [{"file": ex.code.path, "line": d.line,
                              "excerpt": _code_line(ex.code.text, d.line)}
                             for d in located_all[:4]]})
    return {"applicable": True, "components": comps, "flags": flags, "action": act}


def plan_file(source: str) -> str:
    return "codescientist/" + source.split("#", 1)[0]


def _first_line(tree: ast.AST, names: set[str]) -> int:
    lines = [n.lineno for n in ast.walk(tree)
             if (isinstance(n, ast.Name) and n.id in names) or
             (isinstance(n, ast.Attribute) and n.attr in names) or
             (isinstance(n, ast.alias) and (n.asname or n.name).split(".")[-1] in names)]
    return min(lines) if lines else 0


def _code_line(code: str, line: int) -> str:
    ls = code.splitlines()
    return ls[line - 1].strip()[:EXCERPT_MAX] if 0 < line <= len(ls) else ""


def _line(text: str, pos: int) -> str:
    s = text.rfind("\n", 0, pos) + 1
    e = text.find("\n", pos)
    return text[s:e if e >= 0 else len(text)].strip()[:EXCERPT_MAX]


def _log_receipt(ex: Experiment, t: str) -> dict[str, Any]:
    for i, m in enumerate(ex.log_messages, start=1):
        if t in m:
            return {"file": ex.log.path if ex.log else None, "key": f"[{i - 1}].message",
                    "excerpt": m[:EXCERPT_MAX]}
    if ex.stdout is not None and t in ex.stdout.text:
        pos = ex.stdout.text.index(t)
        return {"file": ex.stdout.path, "line": line_of(ex.stdout.text, pos),
                "excerpt": _line(ex.stdout.text, pos)}
    return {}
