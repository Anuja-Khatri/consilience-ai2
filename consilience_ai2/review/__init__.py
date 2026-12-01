"""The CodeScientist reviewer: each written report checked against its own code, results
files and logs. Deterministic; no language model. Kill-only verdicts: ``flag`` (with
receipts), ``no flag found`` or ``undecidable``.

    from consilience_ai2.audit import Tree
    from consilience_ai2.review import PlanIndex, review_experiment
    rec = review_experiment(Tree(root="exp_dir"), PlanIndex("codescientist"))

See ``rules.py`` for the frozen rules and docs/codescientist-reviewer/ for results.
"""

from consilience_ai2.review.engine import markdown, review_experiment, write_receipts
from consilience_ai2.review.plan import PlanIndex
from consilience_ai2.review.rules import RULES, RULES_VERSION

__all__ = ["RULES", "RULES_VERSION", "PlanIndex", "markdown", "review_experiment",
           "write_receipts"]
