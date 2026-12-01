# A program that reads CodeScientist's code before believing its reports

Anu Khatri, 1 Dec 2026. Built with Claude Code under my direction.

**What it is.** Your CodeScientist paper (Jansen et al., Ai2, ACL 2025 Findings) found
that a generated report can say what the code does not do. It concluded that automating
the code-reading review matters most. I built that reviewer as a deterministic program
with no language model inside. It checks each report against its own code, results
files, logs and structured plan. Each experiment gets a flag with receipts, "no flag
found", or "undecidable". A flag is a reason for a human look.

**The main result.**

- On the paper's own example (Table 4, discovery 12), it flags that the agents' actions
  never depend on the knowledge graph. In both conditions the action is `random.choice`.
  This is a development result: the rules were written while looking at Table 4.
- Then I froze the rules and committed a preregistration before opening any raw run.
  On the {review.r2.reviewed} raw runs of the full50 archive outside Table 4 (frozen
  rules, unseen data, descriptive), {review.r2.c1_reports_not_reconciling} of
  {n:review.r2.c1_reports_not_reconciling} readable reports state a number that does not
  reconcile with the run's results files. {review.r2.c2_components_not_invoked} of
  {n:review.r2.c2_components_not_invoked} runs name a component the run never shows
  invoked. {review.r2.c3_setups_not_reconciling} of
  {n:review.r2.c3_setups_not_reconciling} have a setup that does not reconcile.
- Every flag ships a receipt: the report line, the results key or log line, and the
  rule id. Of the unreconciled numbers, {review.r3.frozen.true_mismatch_share}% have no
  mechanical explanation such as rounding or an undeclared statistic, and some flags are
  parser limits. The report lists both plainly.

**Re-run it with one command** (after `consilience-ai2 fetch codescientist
codescientist-example-experiments codescientist-full50`):

```bash
consilience-ai2 review codescientist <experiment_dir>
```

Code, receipts and the full report: github.com/Anuja-Khatri/consilience-ai2, in
`docs/codescientist-reviewer/`.

**The one ask.** Only the 19 Table 4 discoveries have human verdicts, and my rules were
written on them. So I cannot yet test blind whether a flag predicts a human rejection.
Are there internal review notes for CodeScientist runs outside Table 4? With them I would
preregister and run that blind test, and send you the result either way.
