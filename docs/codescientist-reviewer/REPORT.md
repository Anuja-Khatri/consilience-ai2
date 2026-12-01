# The CodeScientist reviewer: report

Written 1 Dec 2026. Rules `codescientist-review-1.0`. Every number below comes from
`results/review.json` and is listed with its label in [NUMBERS.md](NUMBERS.md). The code
was written with Claude Code under Anu's direction.

## Credit

CodeScientist is the work of Peter Jansen, Oyvind Tafjord, Marissa Radensky, Pao
Siangliulue, Tom Hope, Bhavana Dalvi Mishra, Bodhisattwa Prasad Majumder, Daniel S. Weld
and Peter Clark at Ai2: "CodeScientist: End-to-End Semi-Automated Scientific Discovery
with Code-based Experimentation", Findings of ACL 2025, arXiv 2503.22708. Its authors
released the code, the structured plans, the Table 4 experiments and the raw runs. This
report exists because they did. Their paper names the problem this reviewer works on: a
generated report can say something the code does not do. The paper says that automating
the code-reading review matters most.

The CodeScientist code is licensed Apache 2.0. Its README states no separate licence for
the data. Nothing of theirs is redistributed here. Receipts quote short excerpts and
point to paths inside the released archives.

## What the reviewer does

`consilience-ai2 review codescientist <experiment_dir>` reads one experiment directory:
the report, the final run's code, `results.json`, `log.json` and stdout, and the plan
record for that run. It runs three families of deterministic checks. No language model
is involved.

- **C1** takes every number in the report and looks for it in the run's results files. A
  number is exact, matches at the stated precision, is derivable by a declared
  recomputation (mean, count, percentage, difference), is not found, or is contradicted
  by the key its wording points to.
- **C2** reads the components from the structured plan files. It checks that each
  library codeblock the code calls left its runtime trace. It checks that the tested
  component wrote its log lines. In agent experiments, it checks that the tested
  component feeds the actions the agent takes.
- **C3** compares the stated sample size with the rows in the results, the named
  baseline with what ran, training items with evaluation items, and reported numbers
  with literals in the code.

Each experiment gets `flag`, `no flag found` or `undecidable`. A flag is a reason for a
human look. Each flag ships a receipt: the report excerpt, the results or log excerpt
with its path and key or line, and the rule id and version.

## Result 1. Planted defects (synthetic)

**Why.** A check has to find what it is built to find before it is run on real data.

**What ran.** A generator writes synthetic CodeScientist directories. 9 of them each
plant one defect, one per rule. 2 are clean controls. One directory mirrors the paper's
own example: a graph memory is built and logged, and the agent acts at random in both
conditions.

**Numbers.** The reviewer caught 9 of
9 planted defects, each by exactly the planted rule
(synthetic). 2 of 2
clean controls got no flag (synthetic). The rules do what they say on cases built for
them.

## Result 2. The Table 4 experiments (development)

**Why.** These are the only CodeScientist runs with human verdicts. The paper's own
faithfulness example is among them.

**What ran.** C1 to C3 on every directory of the example-experiments archive, and the
same directories with the report read from the `example_papers/` PDFs.

**Counting what is in the folders.** The repository README says 20 candidate
discoveries. The paper's abstract and Table 4 say 19. The archive holds
20 directories and `example_papers/` holds
20 PDFs (descriptive). 19 of
them match a Table 4 row. 1 directory, `basicknowledgesharing`,
has no Table 4 row. Both numbers are right about different things: the folders hold one
experiment that Table 4 does not list. It is reviewed and kept out of the comparison
with the human verdicts.

**Numbers.** The reviewer flagged 9 of 20
directories (development). It flagged 4 of
6 accepted discoveries and 5 of
13 rejected discoveries (development). Discovery 12 is the
paper's example: the report says verified knowledge graphs improved game score, and the
agents never use the graph. C2-ACT flags it (1 of
1, development). The located components `KnowledgeGraph`,
`verify_triple` and `VerificationStats` lie outside the data-flow slice of both
`env.step` calls. In both conditions the action is `random.choice` over the valid
actions. Over all 350 report numbers in the population, C1 found
232 exact, 91 at stated precision and
10 derivable; 17 were not found and
0 contradicted (development). Reading the PDFs in place of the
LaTeX gave the same verdict for 19 of
20 experiments (development).

Among the numbers not found are real differences between report and files. The
`llmgraphverification` report gives a mean of 32.5 graph nodes for the verified
condition, and `results.json` gives 32.4. It gives a density of 0.042, and the mean
over episodes is 0.046. The `basicconfidencesimulation` report gives an SD of 15.8%,
and recomputed from `results.json` it is 16.2%. The existing audit already documents
that last one.

The flags do not separate accepted from rejected discoveries. That was never the claim.
The rules were written while looking at these 20 directories, so these numbers show fit.
The reviewer flags reporting mismatches. The human reviewers mostly rejected for design
reasons (a random-only baseline, an effect that did not hold at larger samples), which
the existing `audit run` targets. The one human reason this reviewer is built for, a
component that is never used, it flags.

## Result 3. The raw runs (frozen rules, unseen data, descriptive)

**Why.** Fit on known cases says little. The test of credibility is the same frozen
rules on data nobody looked at while writing them.

**What ran.** Rules v1.0 were frozen and the preregistration was committed and pushed
first (commit `43d8cf6`). Then the reviewer ran on the full50 archive: 50 ideas,
5 runs each, released as completed experiment directories. The archive holds
104 directories. 11 of them are also in
the Table 4 archive and were excluded. That left 93 runs
(descriptive). No human verdicts exist for them.

**Numbers.** All labelled frozen rules, unseen data, descriptive.

- Verdicts: 41 flagged, 40 with no
  flag found, 12 undecidable, of 93.
- 28 of 77
  reports (where C1 applies) state at least one number that does not reconcile with the
  run's results files.
- 11 of 93 runs
  (with a plan record and readable code) name a component the run never shows invoked.
- 4 of 52 agent runs where C2-ACT
  applies have a tested component that never reaches the agent's actions.
- 10 of 80 runs
  (where C3 applies) have a setup that does not reconcile.
- Over all 1458 report numbers in the population: 938
  exact, 364 at stated precision, 70
  derivable, 86 not found, 0
  contradicted.

**Reading the non-C1 flags after the run.** After the frozen run, each C2 and C3 flag
receipt was read once to describe it. This reading changes no count and no rule. It is
one reader's description, offered so a human knows where to start.

- C2-CB: in several runs the code calls `bootstrap_resampling` or `run_dot_graphviz`, and
  the run's output holds no p value or no `.dot` file. The function was called on a path
  that did not run, or its result was never saved. Each one is worth a look.
- C2-ACT: one flag, `reactivegraphconfidence` copy 2, has the shape of the paper's
  example. The located `GraphBuildingAgent` is outside the slice of the action. The other
  3 come from runs of `simulationconfidenceanalysis`, whose tested component is an
  analysis (a plotting or data-collection function). Such a component should not drive
  the actions. These are limits of locating components by name.
- C2-LOG: all come from runs of 2 ideas (`simplesocialgraphs`,
  `simulationconfidenceanalysis`). The located function writes log text that never
  appears in the run's logs.
- C3-N: some flags read a per-episode quantity as a sample size ("25 corrections per
  episode", "2000 tokens per episode"). These are parser limits. Others, such as "5
  games" where the results hold 15 or 30 rows, are worth a look.
- C3-O: the one flag compares per-episode result records under `train` and `test`, and
  two records happen to be identical. It is a false flag. The rule assumed records under
  those keys are data items.
- C3-B: three reports name a baseline kind (heuristic, ReAct, random) that appears
  nowhere in the run's output or in a called definition.

Every run has a receipt in [receipts/full50/](receipts/full50/). These counts describe
where a human should look first. They do not say how many of the runs are wrong.

## Result 4. Sources of false flags

**Why.** A flag costs a human some time. The reader should know how often C1's flags come
from the checker's own limits.

**What ran.** Every C1 "not found" and "contradicted" number was classified mechanically,
in a fixed order: a derived value with no declared recomputation (a standard deviation,
a ratio, a relative change), formatting (the other percentage scale), rounding (within
one unit of the last printed digit), or a true mismatch. No person reviewed these
classes.

**Numbers.** Development (Table 4 archive), 17 numbers:
35.3% derived with no declared recomputation,
5.9% formatting, 11.8% rounding
and 47.1% true mismatch. Frozen rules, unseen data,
86 numbers:
7.0% derived with no declared recomputation,
22.1% formatting, 9.3%
rounding and 61.6% true mismatch. A "true mismatch"
here means no mechanical explanation was found. It still needs a human to say whether
the report is wrong.

## Limits

- **Kind B is development only.** Only the 19 Table 4 discoveries have human verdicts,
  and the rules were written on them. A blind test of "a flag predicts a human
  rejection" needs fresh labels for runs outside Table 4.
- **C1 can reconcile a number by chance.** A low-precision report number can match an
  unrelated value. In `llmgraphverification` the reported baseline density 0.034
  matches one episode's density, while the mean over episodes is 0.037. C1 errs toward
  no flag.
- **C1 declares four recomputations.** A standard deviation, ratio or relative change in a
  report is "not found". R3 shows how often that happens.
- **C2 locates components by name.** A component whose code shares no name stem with the
  plan is "not located" and never flagged. C2-ACT uses a flow-insensitive,
  over-approximate slice, so it flags only when no data path exists that the analysis
  can see. It misses a component that reaches the action and is still irrelevant to it.
- **C3-N counts rows in results.json.** A report may count units (episodes) that the
  results store only as other rows (steps). C3-O compares only string or record lists.
  Integer seeds index separate folds in these environments.
- **Parsing is regex-level** for report numbers and sample sizes. PDF text adds layout
  noise. The PDF route differs from the LaTeX route on one Table 4 report. No raw run
  had a PDF report without its LaTeX source, so the PDF route ran on Table 4 only.
- **Some R2 flags are parser limits.** The post-run reading above names them: C2-ACT on
  analysis components, C3-N on per-episode quantities, and C3-O on result records. They
  stay in the frozen counts.
- **The archive was not untouched.** The existing audit's held-out tests scored runs from
  the full50 archive with other rules. This reviewer's rules were frozen before any of
  the 93 runs was opened by this build.
- **Scope.** This shows a deterministic verifier working on structured scientific output.
  It claims nothing about cross-field correspondence.

## Re-run

```bash
consilience-ai2 fetch codescientist codescientist-example-experiments codescientist-full50
python analyses/review/run.py r1 && python analyses/review/run.py r2 && python analyses/review/run.py results
```

One experiment: `consilience-ai2 review codescientist <experiment_dir>`.
