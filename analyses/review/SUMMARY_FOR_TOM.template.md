# A small test on CodeScientist's released experiments

Anu Khatri, 1 Dec 2026.

I am building The Consilience, a scientific AI verifier and cross-field discovery
research platform. As a test, I ran my verifier on the experiments your team released
with CodeScientist (Jansen et al., Ai2, Findings of ACL 2025). It compares each written
report with that run's own results files, code and logs. These are the results I found,
and I think some of them may be useful to you.

**What I found.**

- On the paper's own example (Table 4, discovery 12), the verifier flags that both
  agents choose actions at random, so the graph never affects them (development).
- I locked the rules before looking at the raw runs. On the {review.r2.reviewed} full50
  runs outside Table 4 (frozen rules, unseen data, descriptive):
  {review.r2.c1_reports_not_reconciling} of {n:review.r2.c1_reports_not_reconciling}
  readable reports state a number I could not find in that run's results;
  {review.r2.c2_components_not_invoked} of {n:review.r2.c2_components_not_invoked} runs
  name a planned part the run never shows being used;
  {review.r2.c3_setups_not_reconciling} of {n:review.r2.c3_setups_not_reconciling} have
  a stated setup that does not match the files.
- Each flag has a receipt with the report line and the file it was compared against.
  A flag only means a person may want to look. Some flags are my verifier's own
  mistakes, and the report lists them.

**Re-run:** `consilience-ai2 review codescientist <experiment_dir>`. The write-up and
receipts are in github.com/Anuja-Khatri/consilience-ai2, under
`docs/codescientist-reviewer/`.

I may have misread parts of your data, and I would be very glad of any correction or
feedback. Thank you for releasing all of it. This test was only possible because you
did.

(The code was written with Claude Code under my direction.)
