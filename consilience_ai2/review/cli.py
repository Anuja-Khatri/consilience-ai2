"""``consilience-ai2 review codescientist <experiment_dir>``: the CodeScientist reviewer.

    consilience-ai2 review codescientist DIR [--plan-repo PATH] [--out DIR]

DIR is one experiment directory (``history.json``, ``modal-python-*/``, ``report/``) or a
directory of them. The structured plans are read from ``PATH/data/all-experiments.json``
and ``PATH/data/ideastore.json`` (a CodeScientist checkout); without ``--plan-repo`` the
pinned ``codescientist`` source in the fetch cache is used when it is there, and C2 is not
applicable otherwise. Prints one line per experiment
(``<id>: flag C1-NOTFOUND C3-N`` / ``no flag found`` / ``undecidable (<reason>)``) and
writes ``<id>.json`` and ``<id>.md`` receipts into ``--out`` (default: ``DIR``).

Exit 0 when no experiment is flagged, 1 when one is (or on unreadable input), 2 on a
usage error. No language model and no network are used.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from consilience_ai2.audit.adapters import Tree, is_codescientist_experiment
from consilience_ai2.review.engine import review_experiment, write_receipts
from consilience_ai2.review.plan import PlanIndex
from consilience_ai2.review.rules import RULES_VERSION


def register(subparsers) -> None:
    p = subparsers.add_parser(
        "review", help="the CodeScientist reviewer: report against code, results and logs",
        description="Checks each written report against its own code, results files and "
        "logs, and flags mismatches with receipts (rules " + RULES_VERSION + ").")
    sub = p.add_subparsers(dest="review_command", metavar="<subcommand>")
    r = sub.add_parser("codescientist", help="review CodeScientist experiment directories")
    r.add_argument("path", help="an experiment directory, or a directory of them")
    r.add_argument("--plan-repo", metavar="PATH", default=None,
                   help="CodeScientist checkout holding data/all-experiments.json and "
                   "data/ideastore.json (default: the fetch cache, if present)")
    r.add_argument("--out", metavar="DIR", default=None,
                   help="where to write <id>.json and <id>.md receipts (default: DIR)")
    r.set_defaults(func=run)
    p.set_defaults(func=lambda args: (p.print_help(sys.stderr), 2)[1])


def default_plans() -> PlanIndex | None:
    try:
        from consilience_ai2.fetch import require
        return PlanIndex(require("codescientist"))
    except Exception:  # noqa: BLE001 - the cache is optional
        return None


def run(args: argparse.Namespace) -> int:
    path = Path(args.path)
    if not path.is_dir():
        print(f"review: {path} is not a directory", file=sys.stderr)
        return 1
    plans = PlanIndex(args.plan_repo) if args.plan_repo else default_plans()
    if plans is None:
        print("review: no plan files found; C2 is not applicable "
              "(pass --plan-repo or run `consilience-ai2 fetch codescientist`)", file=sys.stderr)
    t = Tree(root=path)
    if is_codescientist_experiment(t):
        exps = [(path.name, t)]
    else:
        exps = [(d, t.sub(d)) for d in t.subdirs() if is_codescientist_experiment(t.sub(d))]
    if not exps:
        print(f"review: no CodeScientist experiment directory in {path}", file=sys.stderr)
        return 1
    out = Path(args.out) if args.out else path
    flagged = 0
    for name, sub in exps:
        rec = review_experiment(sub, plans, exp_id=name)
        write_receipts(rec, out)
        if rec["verdict"] == "flag":
            flagged += 1
            print(f"{name}: flag {' '.join(rec['reasons'])}")
        elif rec["verdict"] == "undecidable":
            print(f"{name}: undecidable ({rec['undecidable_reason']})")
        else:
            print(f"{name}: no flag found")
    print(f"review ({RULES_VERSION}): {len(exps)} experiments, {flagged} flagged; "
          f"receipts in {out}")
    return 1 if flagged else 0
