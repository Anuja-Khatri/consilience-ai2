# Dev log: the CodeScientist reviewer

Append-only. Each entry has its date. The code was written with Claude Code under Anu's
direction, from the build brief `docs/verifier-audits/01-build-brief-codescientist-reviewer.md`
in the consilience-docs repository (branch `verifier-audits`).

---

## 1 Dec 2026: setup

- `pwd`: `/home/user/consilience-ai2`.
- `git remote -v`: `origin https://github.com/Anuja-Khatri/consilience-ai2`. This is the
  right repository.
- `git branch`: `main`, up to date with `origin/main` at `fee04b9`. The branch
  `codescientist-reviewer` was created from it.
- Data came through the repository's own `consilience-ai2 fetch`, with every SHA-256
  verified: `codescientist` (git, commit `778b146`), `codescientist-example-experiments`
  (the Table 4 archive) and `codescientist-full50` (the raw runs, read in place as a zip).
- The full50 archive was listed by directory name and file name only. No report, log or
  results file in it was opened before the preregistration commit.
- The existing test suite passes on `main` before any change.

## 1 Dec 2026: Step 0, inventory of the existing audit against Section 4 of the brief

What `audit run` (rules v0.2, `audit-rules-2`) already does, and what Section 4 asks for.

| Brief item | What exists | Gap |
|---|---|---|
| C1 number reconciliation | A1 checks every decimal and percentage in the report against any number printed anywhere in the run's output, the code literals and the plan, at printed precision. It also passes a derived ratio, relative change or difference of two numbers in the same sentence. | A1 gives pass, warning or error. It does not give the five outcomes the brief names (exact, after precision, derivable by a declared recomputation, not found, contradicted). It never says "contradicted". It does not record the results file key a number came from. It does not recompute means, counts or percentages over the lists in `results.json`. It counts a match in a code literal or the plan as support, which is not the run's results. Integers are skipped. It never reads a PDF. **Build all of C1.** Reuse `core.numbers` (tokens, printed precision) and the LaTeX mask. |
| C2 component usage | R5 is static only: a top-level function or class outside the backward slice of every print or save is "built but unused". It reads no plan and no log. It flags nothing on Table 4 discovery 12 (the graph case). | No reading of the structured plan (`data/all-experiments.json`, `data/ideastore.json`). No check against execution logs. No check that the tested component reaches the agent's actions. **Build all of C2.** Reuse the R5 slicer (`codeanalysis._Slicer`) with a different sink: the argument of the environment's `step` call. |
| C3 sample size | A2 checks a stated n against printed n, `results.json` sample-size keys, list lengths or code constants, as a warning. R3 checks n against a power floor. | A2 accepts a code constant as support, so a stated n that matches the plan but not the rows passes. **Build C3-N**: the stated n against the rows or episodes actually present in `results.json`. |
| C3 baseline | R1 checks only for a random-only comparator. | Nothing checks that a baseline the report names was executed. **Build C3-B.** |
| C3 train/eval overlap | Nothing. | **Build C3-O**, applied wherever both sets are recorded. |
| C3 hard-coded results | R4: a reported number equals a numeric literal on the code's output path. | Reuse R4 as it is (`checks.check_r4`), called from the new command and labelled C3-H. |
| Verdict grammar | pass, flag(warning), flag(error), refuse. | The brief wants `flag`, `no flag found` and `undecidable`, and never "pass". **New verdict function** for the new command only. |
| Receipts | Each check carries file, line, offsets and SHA-256. | Receipts need the report excerpt, the results or log excerpt with path and key or line, and the rule id and version. **New receipt record.** |
| Plan files | Not read by the audit. The analyses read `metaanalysis/` only. | **New loader** for the structured plan, keyed by `experiment_path`. |
| PDF reports | Not read. | **New**: `pdftotext` (poppler) when no LaTeX source exists. |
| Table 4 mapping | `analyses/audit/codescientist_dev.py` holds the 19 Table 4 rows and finds the 20th directory (`basicknowledgesharing`). | Reuse the mapping table as data. Do not edit the file. |
| Numbers lock | `scripts/numbers_lock.py` scans `docs/**/*.md`. | The receipts quote numbers from third-party reports, so `docs/codescientist-reviewer/receipts/` is excluded from the scan, the same way `examples/` is. |

Decisions:

- The new command is `consilience-ai2 review codescientist <experiment_dir>`. It is a new
  component `review`, discovered like the others. `audit run`, its rules and its results
  files stay byte-identical.
- New code lives in `consilience_ai2/review/`. It imports from `consilience_ai2.audit`
  and `consilience_ai2.core`, and changes neither.
- Rule ids are `C1-*`, `C2-*` and `C3-*`. The rule version string is
  `codescientist-review-1.0`.
- The metric split for R2 numbers is `descriptive`, with the caveat "frozen rules,
  unseen data". The registry has no `frozen-unseen` split, and adding one would change
  `core`. NUMBERS.md shows the brief's label in full.

## 1 Dec 2026: first build and development fixes on the Table 4 archive

All of the changes below were made while looking at the 20 Table 4 directories. That is
development data. The full50 runs were not opened.

First run of the new command on the 20 directories: 16 of 20 flagged. Each flag was read
by hand against the raw files. These were parser problems, fixed before the freeze:

1. **C2-ACT missed the graph case.** The R5 slicer treats builtins and imported modules
   as variables a call can change. `isinstance(object_, list)` made `list` depend on the
   graph, and `list(range(...))` then fed the action. Fix, in the new `ActionSlicer`
   subclass only: builtins and imported modules carry no data, except the `random`
   module, whose generator state is real. The audit's R5 is unchanged. After the fix,
   `llmgraphverification` (Table 4 discovery 12, "the agents never use the graph they
   build") is flagged by C2-ACT. Its located components `KnowledgeGraph`,
   `verify_triple` and `VerificationStats` are outside the slice of both `env.step`
   calls. In the five other graph or memory agents, the component reaches the action.
2. **C1-CONTRA linked the wrong key.** "a mean score of 0.127 (SD=0.143)" linked 0.143 to
   `react_mean_score`. Fix: the link window starts after the previous number.
3. **C1 missed nested fields.** Means over `[*].graph_metrics.num_nodes` were not
   computed. Fix: nested dicts inside list items are flattened before columns are built.
4. **C1 missed "percentage points"** after a plain number. Fix: a number followed by
   "percentage points", "pp" or "points" is also compared times 100.
5. **C1 compared signed values.** "mean difference = -0.54" was missed. Fix: signs are
   ignored, as A1 does.
6. **C1 and C3-N read plans as results.** Sentences about the full experiment, future
   work, or with "should", "would", "could", "will" or "planned" are excluded.
   CodeScientist runs a pilot and stops before FULL_EXPERIMENT, and reports describe the
   unrun size.
7. **C2-CB counted an import as a call.** Fix: a call means an `ast.Call` of the name.
8. **The matplotlib trace was unreliable.** Figures may be saved outside `to_save/`. The
   MatPlotLib codeblock now has no runtime trace, and C2-CB does not apply to it.
9. **C3-B read "a ReAct agent" as a named baseline.** Fix: the kind must sit next to
   "baseline" or "control". A called top-level definition whose name has the kind
   ("BaselineReActAgent") also counts as executed. For the kind "random", the `random`
   module in the action slice counts as executed.
10. **C3-N lacked real row counts.** Added: distinct values of a scalar field (50 games
    among 496 prediction rows), counts over two grouping fields (40 episodes per
    condition and task), and total lengths of a list field across rows.

After these fixes: 8 of 20 flagged. Every remaining flag was read by hand. Each points at
a real difference between report and files, or at a number the declared recomputations
do not cover (standard deviations, ratios, relative changes). R3 classifies the latter
mechanically.

Known weakness seen here: a low-precision report number can match an unrelated leaf by
chance. In `llmgraphverification` the reported baseline density 0.034 matches one
episode's density, while the mean over episodes is 0.037. C1 errs toward no flag. This is
a stated limit.

## 1 Dec 2026: tests, more development fixes, the R3 classifier, the PDF route

- **Planted-defect tests** (`tests/review/`). A synthetic generator writes 12 experiment
  directories: 2 clean controls (an agent experiment and a row-table experiment), 9
  directories that each plant one defect (one per rule: C1-NOTFOUND, C1-CONTRA, C2-CB,
  C2-LOG, C2-ACT, C3-N, C3-B, C3-O, C3-H), and 1 directory with no results.json. The tests
  assert that exactly the planted rule fires, that the clean controls get "no flag
  found", that the missing-results directory is "undecidable", and that output is
  byte-identical on re-run. The C2-ACT fixture mirrors the paper's own example: a graph
  memory is built and logged, and the action is `random.choice` in both conditions.
- **C2-ACT, methods of user classes.** The parent slicer treats `memory.update(obs)` as a
  library call that may change `obs`. A tuple assignment then spreads that to every name
  in the tuple. C2-ACT could then almost never fire on an agent that updates a graph from
  observations. Fix, in `ActionSlicer` only: a method of a user class changes its receiver
  and only the parameters it may mutate. This is the same analysis R5 already applies to
  top-level functions.
- **C1 and C3-N overlap.** A stated sample size ("n = 30") fired both rules. Sample-size
  statements now go to C3-N only. C1 lists them as excluded.
- **C1 false reconciliations.** Differences between fields of one row (`step` and `score`
  of one history entry) matched report numbers by chance. Declared differences and
  percentages now use summary objects outside any list, the same key under sibling
  objects, the means of sibling lists of numbers, and grouped means. Grouping applies
  only to top-level row lists. After this change, `basicconfidencesimulation`'s
  "SD = 15.8%" is no longer reconciled by chance. The existing audit already documents
  it as a genuine error (recomputed 16.2%).
- **R3 classifier** (`c1.classify`, part of rules v1.0). It runs on every C1 "not found"
  or "contradicted" number, in this order: a derived value with no declared
  recomputation (standard deviation, median, minimum, maximum, sum, ratio, relative
  change), then formatting (the other percentage scale), then rounding (within one unit
  of the last printed digit), then true mismatch. Its first version matched almost
  anything against per-row values and log numbers. It now uses aggregates only: summary
  leaves outside lists, declared means, differences and percentages, and numbers printed
  to stdout.
- **PDF route.** For R1, every `example_papers/` PDF was also read with `pdftotext` in
  place of the LaTeX. The first pass flagged every report. The cause was PDF layout:
  section numbers, numbers alone on a line (page numbers, axis ticks), and "¡", which is
  how pdftotext renders "<" in LaTeX's OT1 font. These are now excluded for PDF reports
  only. After the fix the PDF route gives the same verdict as the LaTeX route for all but
  one report (`templateworldgeneration`).
- **R2 population.** The full50 archive holds 104 completed directories. 11 of them are
  also in the Table 4 archive, so they are development data. R2 reviews the other 93.
  73 of the 104 share an idea with a Table 4 discovery. They are different runs of the
  same ideas, and none of them was opened.
- **Numbers lock.** `docs/codescientist-reviewer/receipts/` is excluded from the scan
  because it quotes third-party reports. Numbers quoted in this log are allow-listed in
  `scripts/numbers_allowlist/review.txt` with their source, as `audit.txt` does.

Rules v1.0 are frozen from here. The next commit holds the preregistration.

## 1 Dec 2026: preregistration committed, R1, R2, R3

- The preregistration and the frozen rules v1.0 were committed as `43d8cf6`
  (13:53 UTC) and pushed to `origin/codescientist-reviewer` before R2 started.
  `run.py r2` checks that the file is committed and that `consilience_ai2/review/` is
  unchanged since that commit.
- **R1** (development) ran under the frozen rules. A re-run gave byte-identical details.
  Counts in the folders: 20 directories in the archive and 20 PDFs in `example_papers/`.
  19 match a Table 4 row, and 1 (`basicknowledgesharing`) has none. The README's 20 and
  the abstract's 19 are both right: the folders hold one experiment that Table 4 does not
  list. The graph case (discovery 12) is flagged by C2-ACT. All R1 numbers are in
  NUMBERS.md.
- **R2** (frozen rules, unseen data, descriptive) ran on the 93 full50 directories
  outside the Table 4 archive. No rule was changed after the run. 12 runs are
  undecidable: 11 have no report, and 1 has an empty results.json. No run had a PDF-only
  report, so the PDF route ran on Table 4 only.
- **Receipts and model names.** Report excerpts quote model identifiers, and the
  repository's secret scan forbids them in tracked files. `run.py` redacts them to
  "[model name]" when it writes receipts. This happens in the analysis layer, after the
  rules ran, and changes no outcome. The synthetic fixtures use "test-model".
- **Post-run reading of the R2 flags.** Each C2 and C3 receipt was read once, after the
  run, to describe it in REPORT.md. 3 of the 4 C2-ACT flags locate an analysis function
  by name (`simulationconfidenceanalysis`). Some C3-N flags read per-episode quantities
  as sample sizes. The one C3-O flag compares identical per-episode result records.
  These are recorded as parser limits. The frozen counts stand as they are.
- **R3** ran over every C1 "not found" and "contradicted" number in R1 and R2. The shares
  are in NUMBERS.md. No person reviewed the classes.
- The planted-defect results (synthetic) are registered from the same fixtures as the
  tests.

## 1 Dec 2026: summary

- Built `consilience-ai2 review codescientist <dir>` (rules `codescientist-review-1.0`):
  C1 number reconciliation, C2 component usage from the structured plans, and C3 setup
  reconciliation. All checks are deterministic. Verdicts are kill-only, and every flag
  has a receipt.
- Tests: 9 planted defects, one per rule, each caught by exactly that rule, plus 2 clean
  controls with no flag (synthetic). The full suite, lint, numbers lock, marketplace
  check and secret scan pass (`make ci`, strict).
- The preregistration was committed and pushed (`43d8cf6`) before R2. The rules package
  is byte-identical between that commit and the results commit.
- R1 (development): the paper's own graph example is flagged by C2-ACT.
- R2 (frozen rules, unseen data, descriptive): 93 raw runs, with a receipt for each.
  The counts are in NUMBERS.md. Some flags are parser limits, and REPORT.md names them.
- R3: the unreconciled numbers were classified mechanically, with no manual review.
- `audit run`, its rules and its published results are unchanged.
- The open item is the ask to the CodeScientist authors: internal review notes for runs
  outside Table 4, so that a blind test can be run.
- `codescientist-reviewer` is merged into `main` and pushed.

## 1 Dec 2026: changes asked for by Anu after the first write-up

- **The accepted and rejected comparison is removed.** Anu decided that comparing the
  flags with the human verdicts of Table 4 is the wrong test for this verifier, which
  checks reports against their own files and was never meant to predict a human
  rejection. The per-verdict metrics are removed from `results/review.json`, and the
  comparison is gone from REPORT.md, SUMMARY_FOR_TOM.md, the README and the R1 details.
  This departs from Section 5 of PREREGISTRATION.md, which listed that comparison under
  R1. The preregistration is left as committed, and this entry records the departure.
  The ask for internal review notes, which existed only to enable that comparison, is
  dropped as well. Table 4 is still used to count what is in the folders and to find the
  paper's own example (discovery 12). No rule changed, and no R2 number changed.
- **The write-ups are shorter and plainer.** REPORT.md, SUMMARY_FOR_TOM.md and the README
  section now say who is doing this and what was found, without method detail.
