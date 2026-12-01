# Preregistration: the CodeScientist reviewer, rules v1.0

Written 1 Dec 2026, before R2. The commit that adds this file is the proof of the order.
`analyses/review/run.py r2` refuses to run unless this file is committed, and unless
`consilience_ai2/review/` is unchanged since that commit.

The code was written with Claude Code under Anu's direction.

## 1. What is being run

`consilience-ai2 review codescientist <experiment_dir>`, rules version
`codescientist-review-1.0` (`consilience_ai2/review/rules.py`). Every check is
deterministic Python. No language model and no network are used. The same inputs give
byte-identical receipts.

CodeScientist is the system of Jansen, Tafjord, Radensky, Siangliulue, Hope, Dalvi Mishra,
Majumder, Weld and Clark (Ai2), "CodeScientist: End-to-End Semi-Automated Scientific
Discovery with Code-based Experimentation", Findings of ACL 2025, arXiv 2503.22708.

## 2. Inputs read for each experiment

- The run behind the report: the last `modal-python-*` directory with a
  `modal-output/results.json`. Its `main.py` (code), `modal-output/results.json`
  (results), `modal-output/log.json` (log messages), `modal-output/stdout.python.txt`
  (stdout), `modal-output/llm-proxy/experiment-llm-usage.json` (LLM proxy usage) and the
  file names in `modal-output/to_save/`.
- The report: `report/report.tex`, else `report-watermarked/report.tex`, else the first
  `report*/*.pdf`, read with poppler's `pdftotext`.
- The structured plan: the record of `data/all-experiments.json` whose `experiment_path`
  ends in the directory name. It supplies `codeblock_names_to_use` and
  `original_idea.research_idea_name`. It also supplies
  `original_idea.research_idea_required_code_and_resources` entries with
  `where: build`. When that list is empty, the idea's entry in `data/ideastore.json` is
  used. Nothing is read from the report's free text to find components.

## 3. The rules and what each outcome means

The full rule text is in `rules.py` (`RULES`) and is copied into every receipt.

### C1, number reconciliation

Every number token in the report body gets one label.

- **excluded**, with a reason: LaTeX layout (the audit's LaTeX mask, verbatim prompts,
  the title block, the Future Work section); a sample-size statement (C3-N covers it);
  an ambiguous token; a token glued to an identifier, or the second number of a range;
  a bound (`<`, `>`, "over", "about"...); a sentence about the full experiment, future
  work, or with "should", "would", "could", "will" or "planned"; a year; a table,
  figure, section or step number; for a PDF, a number alone on a line or a section
  number. A number that matches no results value but equals a numeric literal of the
  final code is excluded as a setup constant.
- **exact**: a numeric leaf of `results.json` equals it as written. A percentage may
  equal a fraction times 100. A number printed in stdout or log.json also counts when
  the token has at least 2 significant digits.
- **precision**: such a value rounds to it at the printed precision (half-up or
  half-even).
- **derivable**: a declared recomputation agrees at the printed precision. The four
  declared recomputations are mean, count, percentage and difference, as defined in
  `C1_RECOMPUTATIONS`. Nothing else counts.
- **contradicted** (rule C1-CONTRA, a flag): no match, and the words between the
  previous number and this one (within its sentence or table row, at most 80
  characters) contain every content word of exactly one results key's name, with at
  least 2 such words. That key holds a different value.
- **not found** (rule C1-NOTFOUND, a flag): none of the above.

### C2, component usage

- **C2-CB** (flag): the plan names a library codeblock; `main.py` calls its function; the
  codeblock has a fixed runtime trace; the trace is absent. Traces: Logger, log.json holds
  a message; LLM proxy, the usage file records at least one request; bootstrap
  resampling, `p_value` or `num_resamples` appears in results.json, stdout or log.json;
  DOT Graphviz, `to_save/` holds a `.dot` file. Other codeblocks have no trace, and C2-CB
  does not apply to them.
- **C2-LOG** (flag): a tested component (the idea name, or a `build` resource) is located
  in `main.py`. Located means a top-level function or class whose name shares a content
  word stem with the component name, after the fixed stop words. The located code writes
  fixed log or print text (a constant fragment of at least 12 characters). None of those
  fragments appears in log.json messages or stdout.
- **C2-ACT** (flag): `main.py` passes an action to an environment (`step`,
  `performAgentAction`, `take_action`), the report states a task-performance result
  (score, success, reward, performance, completion rate), at least one tested component
  is located, and no located definition is in the backward data-flow slice of the
  action arguments. The slice is the audit's R5 slicer with three stated changes. It
  starts from the action arguments. Builtins and imported modules other than `random`
  carry no data. A method of a user class changes only its receiver and the parameters
  it may mutate.
- A component that cannot be located is **not located**. It is counted, and it is never
  a flag.

### C3, setup reconciliation

- **C3-N** (flag): a stated sample size (`n = k`, or k followed by a sample unit; bounded
  and planned statements skipped) equals no count in results.json. Counts are list
  lengths, per-group counts (one or two string fields), distinct values of a scalar
  field, total lengths of a list field across rows, sums of sibling list lengths, and
  integer count keys outside configuration keys. When results.json holds no count at
  all, the mention is undecidable.
- **C3-B** (flag): the report names a baseline of a fixed kind next to "baseline" or
  "control", outside future or modal sentences, and that kind is not executed. Executed
  means the kind appears in results.json, log.json or stdout, or in the name of a called
  top-level definition. For "random", the `random` module in the action slice also
  counts.
- **C3-O** (flag): sibling `train*` and `test*`/`eval*`/`dev*`/`val*` lists of strings or
  records in results.json share an item. Integer seed lists are not compared.
- **C3-H** (flag): rule R4 of the existing audit (`audit-rules-2`), reused unchanged.

### Verdict

- `flag`: at least one rule fired. Each firing carries a receipt with the report excerpt
  (file, line), the evidence (file, key or line, short excerpt), the rule id, the rule
  text and the rule version.
- `undecidable`: no rule fired, and the report, the final run directory or a parseable
  results.json is missing.
- `no flag found`: otherwise.

The reviewer never outputs "correct", "valid" or "verified true". A flag is a reason for
a human look.

### R3 classes

Every C1 "not found" or "contradicted" number is classified mechanically
(`c1.classify`), in this order:

1. **derived value with no declared recomputation**: a standard deviation (sample or
   population), median, minimum, maximum or sum of a column, or a ratio or relative
   change of two summary values, agrees at the printed precision.
2. **formatting**: an aggregate value agrees once the number is read at the other
   percentage scale.
3. **rounding**: an aggregate value lies within one unit of the last printed digit.
4. **true mismatch**: none of these.

"Aggregate" means a summary leaf outside any list, a declared mean, difference or
percentage, or a number printed to stdout. No person reviews these classes.

## 4. Datasets

All of them come through `consilience-ai2 fetch` and are verified by SHA-256 or commit.
None is redistributed.

| Source | Pin |
|---|---|
| `codescientist` (git) | commit `778b146acf454d9400ed09fc1eb95d3d5cbb6a14` |
| `data/all-experiments.json` | sha256 `46d196cded9bce26e613530c455d8e1d18f60094d0ccb7beef5e150a85be24a2` |
| `data/ideastore.json` | sha256 `5298ccdd8cbbd66991f4e98a85ce9845fab27f1d4c8bb63ccb955d004f90872b` |
| `codescientist-example-experiments` (Table 4 archive) | sha256 `21d2b98599dca158986f75712bde9b928edaa5ccc708438aba8c6c6d2df39c40` |
| `codescientist-full50` (raw runs) | sha256 `e0cd9d5ac32a859171c11d7a1f3b88b5525d9ca674ed40e6c6197ebcd1cc433a` |

- **R1, development.** All 20 directories of the Table 4 archive, and all 20 PDFs in
  `example_papers/` (6) and `example_papers/rejected_papers/` (14) for the PDF route.
- **R2, frozen rules, unseen data.** Every directory under the single top folder of the
  full50 archive (104), minus the 11 that are also in the Table 4 archive:
  `actionoutcometrackingcopy5followon1-20250209-154714`,
  `cookinggraphexplorercopy4-20250204-164020`,
  `llmgraphverificationcopy3-20250204-151006`,
  `simpleaffordanceexplorationcopy5-20250204-183313`,
  `simplegoalexplorercopy4-20250204-151112`,
  `simplemetaphorgraphcopy1-20250204-193736`,
  `simpleplanningagentcopy3-20250204-151159`,
  `simplesocialgraphscopy4-20250204-193237`,
  `simpletemplatediscoverycopy4-20250204-161704`,
  `templateworldgenerationcopy5-20250204-175513`,
  `wordnetcookingexplorationcopy2-20250204-150930`. That leaves 93. None of the 93 was
  opened before this commit. The existing audit's held-out tests did score runs from
  this archive with other rules. This reviewer's rules were written without them.

## 5. What will be reported

Every number goes into `results/review.json`, and from there into
`docs/codescientist-reviewer/NUMBERS.md`, with its denominator and label.

**R1 (label: development).**
- The counts in the folders: directories in the Table 4 archive, PDFs in
  `example_papers/`, Table 4 rows matched, directories with no Table 4 row. The
  difference between the README's 20 and the abstract's 19 is stated.
- Flagged experiments of 20, and verdict counts.
- Flagged of the 6 accepted and of the 13 rejected discoveries, overall and per rule.
- Whether discovery 12 (the graph case) is flagged by C2-ACT.
- C1 outcome counts over all numbers.
- PDF route: experiments with the same verdict as the LaTeX route.

**R2 (label: frozen rules, unseen data, descriptive).**
- Directories in the archive, Table 4 directories excluded, experiments reviewed.
- Verdict counts.
- Reports with at least one C1-NOTFOUND or C1-CONTRA, of those where C1 applies.
- Experiments with C2-CB or C2-LOG, of those with a plan record and readable code.
- Experiments with C2-ACT, of those where C2-ACT applies.
- Experiments with any C3 flag, of those where C3 applies.
- Experiments per rule, and C1 outcome counts over all numbers.
- A receipt for every experiment.

**R3.** The number of C1 "not found" and "contradicted" results in R1 and in R2, and the
count and share of each class, reported separately for R1 (development) and R2 (frozen
rules, unseen data).

No hypothesis is tested. No human verdicts exist for the R2 runs, so R2 makes no claim
about whether a flag predicts a human rejection. A blind test of that needs fresh human
labels.
