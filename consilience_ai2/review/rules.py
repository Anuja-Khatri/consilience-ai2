"""Rules v1.0 of the CodeScientist reviewer (``codescientist-review-1.0``).

Every rule is deterministic Python: no language model, no network. The rule text below
is the frozen definition; ``docs/codescientist-reviewer/PREREGISTRATION.md`` repeats it
and says what each outcome means.

Verdict grammar (kill-only). Each experiment gets exactly one of:

- ``flag``: at least one rule below fired. Each firing carries a receipt.
- ``no flag found``: every rule ran on readable inputs and none fired.
- ``undecidable``: no rule fired and an input the rules need is missing or unreadable
  (no report text, no final run directory, no parseable ``results.json``).

The reviewer never says an experiment is correct, valid or true.
"""

from __future__ import annotations

RULES_VERSION = "codescientist-review-1.0"

VERDICTS = ("flag", "no flag found", "undecidable")

RULES: dict[str, str] = {
    "C1-NOTFOUND": (
        "A number stated in the report (population defined in C1 below) agrees with no "
        "value in the run's results files: not as written, not at the precision the report "
        "states, and not by a declared recomputation (mean, count, percentage, difference)."),
    "C1-CONTRA": (
        "A number stated in the report is linked by its wording to one results key (every "
        "content word of the key's name appears in the text just before the number), the "
        "key holds a different value at the stated precision, and the number matches no "
        "other results value."),
    "C2-CB": (
        "The structured plan names a library codeblock, the final code calls that "
        "codeblock's function, the codeblock leaves a fixed runtime trace, and the trace is "
        "absent from the run's output (for example the LLM proxy recorded zero requests)."),
    "C2-LOG": (
        "A component the structured plan says the experiment tests (the idea name, or a "
        "required resource marked 'build') is located in the final code, the located code "
        "writes fixed log or print text, and none of that text appears in the run's log or "
        "stdout: the logs never show the component invoked."),
    "C2-ACT": (
        "In an agent experiment (the code passes an action to an environment's step call) "
        "whose report states a task-performance result (score, success, reward, "
        "performance), no located code of a tested component lies in the backward data-flow "
        "slice of the action passed to the environment: the agent's actions never depend "
        "on the component."),
    "C3-N": (
        "A sample size the report states (n = k, or k followed by a sample unit) equals no "
        "row or episode count actually present in results.json: no list length, no "
        "per-group count, no sum of sibling list lengths, and no count key outside the "
        "configuration."),
    "C3-B": (
        "The report names a baseline of a fixed kind (random, ReAct, greedy, heuristic, "
        "rule-based, oracle, zero-shot, few-shot, chain-of-thought, hypothesizer, "
        "plan-and-execute) and that kind appears nowhere in the run's results.json, log or "
        "stdout: the named baseline was not executed in the run behind the report."),
    "C3-O": (
        "results.json records a training set and an evaluation set as lists of strings or "
        "records under sibling keys, and the two lists share an item."),
    "C3-H": (
        "Hard-coded result: rule R4 of the existing audit (audit-rules-2), reused "
        "unchanged. A reported decimal or percentage equals a numeric literal with at least "
        "two significant digits written in the code on the output path."),
}

# C1 outcomes, one per number in the population. Numbers outside the population get
# ``excluded`` with the reason, and are counted.
C1_OUTCOMES = ("exact", "precision", "derivable", "not found", "contradicted")
C1_EXCLUDED = "excluded"

# Declared recomputations for C1 "derivable" (nothing else is tried).
C1_RECOMPUTATIONS = {
    "mean": "mean of a list of numbers or booleans in results.json (fields of nested "
            "objects inside list items included); for a top-level list of rows, also the "
            "mean within each group of one string field with 2 to 12 distinct values",
    "count": "length of a list, number of true values of a boolean field, or size of a group",
    "percentage": "a ratio of two sibling integers (a <= b) in one summary object, as a "
                  "fraction or times 100; any value above times 100 when the report prints %",
    "difference": "absolute difference of two sibling numbers in one summary object (not "
                  "inside a list), of the same key under two sibling objects, of the means of "
                  "two sibling lists of numbers, or of one grouped mean across two groups",
}

# Minimum significant digits for a match found only in text outputs (stdout, log.json).
C1_TEXT_MIN_SIG = 2
# Context window (characters before a number, within its sentence or table row) for C1-CONTRA.
C1_LINK_WINDOW = 80
# Maximum characters of any excerpt copied into a receipt (no data is redistributed).
EXCERPT_MAX = 240

RULE_CONSTANTS = {
    "C1_TEXT_MIN_SIG": C1_TEXT_MIN_SIG,
    "C1_LINK_WINDOW": C1_LINK_WINDOW,
    "EXCERPT_MAX": EXCERPT_MAX,
    "GROUP_DISTINCT_MIN": 2,
    "GROUP_DISTINCT_MAX": 12,
    "LOG_TEMPLATE_MIN_CHARS": 12,
}
