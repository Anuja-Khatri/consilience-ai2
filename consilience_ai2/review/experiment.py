"""Load one CodeScientist experiment directory for the reviewer.

The run behind the report is the last ``modal-python-*`` directory that has a
``modal-output/results.json`` (the same choice ``audit run`` makes). The report is
``report/report.tex``, else ``report-watermarked/report.tex``, else the text of the first
``report*.pdf`` under ``report/`` (read with poppler's ``pdftotext`` when it is
installed). A directory or a prefix inside a zip archive is read in place.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from consilience_ai2.audit.adapters import Tree, _cs_final_dir, _text, latex_mask
from consilience_ai2.core.hashing import sha256_bytes


@dataclass
class Source:
    """One input file: its path inside the experiment and its SHA-256."""

    path: str
    sha256: str
    text: str


@dataclass
class Experiment:
    id: str
    final: str | None = None
    report: Source | None = None
    report_kind: str | None = None          # "tex" or "pdf"
    report_mask: list[tuple[int, int]] = field(default_factory=list)
    code: Source | None = None
    results: Any = None
    results_src: Source | None = None
    results_error: str | None = None
    stdout: Source | None = None
    log: Source | None = None
    log_messages: list[str] = field(default_factory=list)
    llm_usage: Any = None
    llm_usage_src: Source | None = None
    saved_files: list[str] = field(default_factory=list)
    inputs: list[tuple[str, str]] = field(default_factory=list)
    problems: list[str] = field(default_factory=list)
    tree: Tree | None = None

    def masked(self, start: int, end: int) -> bool:
        return any(s <= start < e or s < end <= e for s, e in self.report_mask)


# Extra spans of a LaTeX report that hold no result claims: verbatim prompts, the title
# block, and the Future Work section (plans, not results).
_EXTRA_MASKS = [
    re.compile(r"\\begin\{verbatim\}.*?\\end\{verbatim\}", re.S),
    re.compile(r"\\(?:title|author|date)\{[^}]*\}"),
    re.compile(r"\\section\*?\{Future Work\}.*?(?=\\section|\\end\{document\})", re.S | re.I),
]


def report_mask(text: str) -> list[tuple[int, int]]:
    spans = list(latex_mask(text))
    for rx in _EXTRA_MASKS:
        spans.extend((m.start(), m.end()) for m in rx.finditer(text))
    return sorted(spans)


def pdf_text(data: bytes) -> tuple[str | None, str | None]:
    """(text, problem). Uses ``pdftotext`` (poppler); no other PDF reader is tried."""
    exe = shutil.which("pdftotext")
    if exe is None:
        return None, "report is a PDF and pdftotext (poppler) is not installed"
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "report.pdf"
        p.write_bytes(data)
        try:
            out = subprocess.run([exe, "-enc", "UTF-8", str(p), "-"], capture_output=True,
                                 timeout=120, check=False)
        except (OSError, subprocess.TimeoutExpired) as exc:
            return None, f"pdftotext failed: {exc}"
    if out.returncode != 0:
        return None, f"pdftotext exit {out.returncode}"
    return out.stdout.decode("utf-8", errors="replace"), None


def load_experiment(t: Tree, exp_id: str | None = None,
                    report_pdf: tuple[str, bytes] | None = None) -> Experiment:
    """``report_pdf`` = (label, bytes) reads that PDF as the report instead of the LaTeX
    source (used to compare the PDF route with the LaTeX route)."""
    eid = exp_id or t.label.rstrip("/").split("/")[-1]
    ex = Experiment(id=eid, tree=t)

    def src(rel: str) -> Source | None:
        if not t.exists(rel):
            return None
        b = t.read(rel)
        s = Source(rel, sha256_bytes(b), _text(b))
        ex.inputs.append((rel, s.sha256))
        return s

    final = _cs_final_dir(t)
    ex.final = final
    if final is None:
        ex.problems.append("no modal-python-* run directory")
    else:
        ex.code = src(f"{final}/main.py")
        ex.stdout = src(f"{final}/modal-output/stdout.python.txt")
        ex.log = src(f"{final}/modal-output/log.json")
        if ex.log is not None:
            try:
                entries = json.loads(ex.log.text)
                if isinstance(entries, list):
                    ex.log_messages = [str(e.get("message", "")) if isinstance(e, dict)
                                       else str(e) for e in entries]
            except ValueError:
                ex.problems.append("log.json is not valid JSON")
        ex.results_src = src(f"{final}/modal-output/results.json")
        if ex.results_src is None:
            ex.results_error = "no results.json in the final run"
        else:
            try:
                ex.results = json.loads(ex.results_src.text)
            except ValueError as exc:
                ex.results_error = f"results.json is not valid JSON: {exc}"
        ex.llm_usage_src = src(f"{final}/modal-output/llm-proxy/experiment-llm-usage.json")
        if ex.llm_usage_src is not None:
            try:
                ex.llm_usage = json.loads(ex.llm_usage_src.text)
            except ValueError:
                ex.llm_usage = None
        pre = f"{final}/modal-output/to_save/"
        ex.saved_files = sorted(n[len(pre):] for n in t.names() if n.startswith(pre))
    if report_pdf is not None:
        label, b = report_pdf
        text, problem = pdf_text(b)
        ex.inputs.append((label, sha256_bytes(b)))
        if text is not None and text.strip():
            ex.report = Source(label, sha256_bytes(b), text)
            ex.report_kind = "pdf"
        else:
            ex.problems.append(problem or "PDF report has no text")
        return ex
    for rel in ("report/report.tex", "report-watermarked/report.tex"):
        s = src(rel)
        if s is not None:
            ex.report, ex.report_kind = s, "tex"
            ex.report_mask = report_mask(s.text)
            break
    if ex.report is None:
        pdfs = sorted(n for n in t.names() if re.match(r"report[^/]*/[^/]*\.pdf$", n))
        if pdfs:
            b = t.read(pdfs[0])
            text, problem = pdf_text(b)
            ex.inputs.append((pdfs[0], sha256_bytes(b)))
            if text is not None and text.strip():
                ex.report = Source(pdfs[0], sha256_bytes(b), text)
                ex.report_kind = "pdf"
            else:
                ex.problems.append(problem or "PDF report has no text")
        else:
            ex.problems.append("no report (report.tex or report PDF)")
    return ex


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def line_text(text: str, offset: int) -> str:
    s = text.rfind("\n", 0, offset) + 1
    e = text.find("\n", offset)
    return text[s:e if e >= 0 else len(text)].strip()
