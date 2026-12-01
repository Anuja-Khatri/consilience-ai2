"""The structured experiment plans of the CodeScientist repository.

``data/all-experiments.json`` holds one record per experiment run (``experiment_list``),
with ``experiment_path`` (``generated-experiments/<dir>/``), ``codeblock_names_to_use``
and ``original_idea`` (``research_idea_name``, ``research_idea_required_code_and_resources``
with ``name``/``description``/``where``). ``data/ideastore.json`` holds the ideas by
``id``; it fills in an idea field the run record lacks. Components are read from these
structured fields only, never from the free text of a report.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from consilience_ai2.core.hashing import sha256_file


@dataclass
class Component:
    name: str
    kind: str          # "codeblock" | "build" | "idea"
    source: str        # where in the plan it was read


@dataclass
class Plan:
    dir: str
    idea_name: str | None
    idea_id: str | None
    codeblocks: list[str] = field(default_factory=list)
    components: list[Component] = field(default_factory=list)
    source: str = ""


class PlanIndex:
    """Plans keyed by experiment directory name."""

    def __init__(self, repo: str | Path):
        self.repo = Path(repo)
        ae = self.repo / "data" / "all-experiments.json"
        ib = self.repo / "data" / "ideastore.json"
        self.inputs = [(f"codescientist/data/{p.name}", sha256_file(p)) for p in (ae, ib)
                       if p.is_file()]
        self.by_dir: dict[str, dict[str, Any]] = {}
        self.ideas: dict[str, dict[str, Any]] = {}
        if ib.is_file():
            for idea in json.loads(ib.read_text(encoding="utf-8")):
                if isinstance(idea, dict) and idea.get("id"):
                    self.ideas[str(idea["id"])] = idea
        if ae.is_file():
            data = json.loads(ae.read_text(encoding="utf-8"))
            for i, e in enumerate(data.get("experiment_list") or []):
                p = (e.get("experiment_path") or "").rstrip("/")
                if p:
                    self.by_dir[p.split("/")[-1]] = {"index": i, "record": e}

    def get(self, dirname: str) -> Plan | None:
        hit = self.by_dir.get(dirname)
        if hit is None:
            return None
        e, i = hit["record"], hit["index"]
        oi = e.get("original_idea") or {}
        idea_id = e.get("idea_id") or oi.get("id")
        store = self.ideas.get(str(idea_id), {}) if idea_id else {}
        src = f"data/all-experiments.json#experiment_list[{i}]"
        name = oi.get("research_idea_name") or store.get("research_idea_name")
        plan = Plan(dir=dirname, idea_name=name, idea_id=idea_id, source=src)
        plan.codeblocks = list(e.get("codeblock_names_to_use") or
                               oi.get("research_idea_codeblocks") or
                               store.get("research_idea_codeblocks") or [])
        for cb in plan.codeblocks:
            plan.components.append(Component(cb, "codeblock", f"{src}.codeblock_names_to_use"))
        if name:
            plan.components.append(Component(name, "idea",
                                             f"{src}.original_idea.research_idea_name"))
        req = oi.get("research_idea_required_code_and_resources")
        req_src = f"{src}.original_idea.research_idea_required_code_and_resources"
        if not req:
            req = store.get("research_idea_required_code_and_resources") or []
            req_src = f"data/ideastore.json#{idea_id}.research_idea_required_code_and_resources"
        for r in req or []:
            if isinstance(r, dict) and r.get("where") == "build" and r.get("name"):
                plan.components.append(Component(str(r["name"]), "build", req_src))
        return plan
