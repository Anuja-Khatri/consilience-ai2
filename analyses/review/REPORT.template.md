# Checking CodeScientist reports against their own files: what I found

1 Dec 2026. Every number below is listed with its label in [NUMBERS.md](NUMBERS.md).

## Who I am and why I did this

I am building The Consilience, a scientific AI verifier and cross-field discovery
research platform. As a test of my verifier, I ran it on the experiments that the
CodeScientist team released. These are the results I found. I hope some of them are
useful to the CodeScientist authors. I may well have misread parts of their data, and I
would be glad to be corrected.

The code was written with Claude Code under my direction.

## Credit

CodeScientist is the work of Peter Jansen, Oyvind Tafjord, Marissa Radensky, Pao
Siangliulue, Tom Hope, Bhavana Dalvi Mishra, Bodhisattwa Prasad Majumder, Daniel S. Weld
and Peter Clark at Ai2: "CodeScientist: End-to-End Semi-Automated Scientific Discovery
with Code-based Experimentation", Findings of ACL 2025, arXiv 2503.22708. They released
the code, the plans, the Table 4 experiments and the raw runs. This test was only
possible because they did. Their paper already points out that a generated report can
differ from what the code does. My test is a small follow-up to that observation.

The CodeScientist code is licensed Apache 2.0. Its README states no separate licence for
the data. I redistribute none of it. The receipts quote short excerpts and point to
paths in the released archives.

## What I checked

For each experiment, I compared the written report with that run's own results files,
code and logs. I looked at three things: whether the numbers in the report appear in
the results, whether the parts named in the experiment plan show up as used in the run,
and whether the stated setup (sample size, baseline) matches what ran. Each experiment
got "flag", "no flag found" or "undecidable". A flag only means a person may want to
look. It does not mean the experiment is wrong.

## Result 1. A sanity check on made-up examples (synthetic)

Before using real data, I checked the verifier on made-up experiments with one planted
mistake each. It caught {review.synthetic.planted_caught} of
{n:review.synthetic.planted_caught} planted mistakes and raised nothing on
{review.synthetic.clean_no_flag} of {n:review.synthetic.clean_no_flag} clean examples
(synthetic). This only shows the verifier does what it was built to do.

## Result 2. The Table 4 experiments (development)

**Counting what is in the folders.** The repository README mentions 20 candidate
discoveries and the paper's abstract mentions 19. The archive holds
{review.r1.dirs_example_experiments} experiment directories and `example_papers/` holds
{review.r1.pdfs_example_papers} PDFs (descriptive). {review.r1.table4_rows_matched} of
them match a Table 4 row, and {review.r1.extra_dirs} (`basicknowledgesharing`) does not.
So both numbers seem right, counting slightly different things.

**The paper's own example.** The paper describes a report saying a graph-using agent
beat the baseline, where neither agent used the graph. My verifier flags this
experiment ({review.r1.graph_case_c2act} of {n:review.r1.graph_case_c2act},
development). In its code, both agents choose their actions at random, so the graph
never affects what they do.

**Other notes.** The verifier flagged {review.r1.flagged} of {n:review.r1.flagged}
directories (development). A few flags point at small differences between a report and
its files. For example, the `llmgraphverification` report gives a mean of 32.5 graph
nodes and its results file gives 32.4. The `basicconfidencesimulation` report gives an
SD of 15.8%, and the results file gives about 16.2%. These are small, and easy to miss
by eye. I built the verifier while looking at these 20 experiments, so these numbers
show fit to known cases.

## Result 3. The raw runs (frozen rules, unseen data, descriptive)

I locked the verifier's rules and published that commit (`{prereg_commit}`) before
opening any of these runs. The full50 archive holds {review.r2.dirs_in_archive}
completed experiment directories. {review.r2.excluded_table4} of them are also in the
Table 4 archive, so I left them out. That leaves {review.r2.reviewed} runs.

- {review.r2.c1_reports_not_reconciling} of {n:review.r2.c1_reports_not_reconciling}
  readable reports state at least one number I could not find in that run's results
  files.
- {review.r2.c2_components_not_invoked} of {n:review.r2.c2_components_not_invoked} runs
  name a part of the plan that the run's output never shows being used.
- {review.r2.c2_act_flagged} of {n:review.r2.c2_act_flagged} agent runs have a tested
  part that never seems to affect the agent's actions.
- {review.r2.c3_setups_not_reconciling} of {n:review.r2.c3_setups_not_reconciling} runs
  have a stated setup that does not match the files.
- {review.r2.verdict.undecidable} of {review.r2.reviewed} runs could not be checked,
  mostly because they have no report.

Every run has a receipt in [receipts/full50/](receipts/full50/), with the report line
and the file it was compared against.

**Some of these flags are my verifier's own mistakes.** When I read the receipts
afterwards, some flags turned out to be misreadings. Three of the four "never affects
the actions" flags point at plotting code, which is not meant to affect actions. A few
setup flags read phrases like "25 corrections per episode" as a sample size. The one
training and test overlap flag is a false alarm. I left them in the counts, because I
did not want to change the rules after seeing the data.

## Result 4. Why some numbers did not match

Of the numbers I could not find in the results, I sorted each one into a likely cause.
For the raw runs ({n:review.r3.frozen.true_mismatch} numbers):
{review.r3.frozen.rounding_share}% look like rounding,
{review.r3.frozen.formatting_share}% look like a percentage written on another scale,
{review.r3.frozen.derived_undeclared_share}% look like a statistic my verifier does not
compute (such as a standard deviation or a ratio), and
{review.r3.frozen.true_mismatch_share}% have no simple explanation (frozen rules, unseen
data, descriptive). For the Table 4 archive ({n:review.r3.dev.true_mismatch} numbers),
the same shares are {review.r3.dev.rounding_share}%, {review.r3.dev.formatting_share}%,
{review.r3.dev.derived_undeclared_share}% and {review.r3.dev.true_mismatch_share}%
(development). "No simple explanation" still needs a person to say whether anything is
wrong.

## Limits

- A flag is a reason to look, not a finding of error. Some flags are my verifier's
  mistakes, as described above.
- The verifier can also miss things. A number can match an unrelated value by chance.
- It reads text with fixed patterns, so it can misread unusual wording.
- The samples are small.
- This test shows only that a verifier like mine can work on structured scientific
  output. It makes no claim about anything wider.

## Re-run

```bash
consilience-ai2 review codescientist <experiment_dir>
```
