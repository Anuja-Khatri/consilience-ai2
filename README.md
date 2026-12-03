# consilience-ai2

Rule-based checks for the outputs of AI research agents, tried on data that Ai2 and
its collaborators have openly released.

**Independent work, not affiliated with or endorsed by the Allen Institute for AI (Ai2).**

> **Method and code.** The package code, the check definitions, the analysis
> scripts and the detailed tool documents are withheld under The Consilience's
> protect-first policy. They are available to reviewers and collaborators on
> request: email anuja@theconsilience.io. See [`METHOD_ACCESS.md`](METHOD_ACCESS.md).

## At a glance

- **What it checks:** the outputs of AI research agents: whether each quote is word
  for word in its source, whether the numbers in a write-up appear in the run's own
  output, whether a report matches its own code and logs, and whether a reproduction
  actually decides anything. The checks give the same answer every time and call no
  language model.
- **Why it matters:** research agents write fluent reports full of citations and
  numbers. Checking them by hand does not scale, and a model reviewer can share the
  blind spots of the model it reviews.
- **Who it is for:** people using or building AI research agents, especially Ai2's
  Asta tools, Theorizer, AutoDiscovery and CodeScientist.
- **Tested on:** data that Ai2 and its collaborators released openly. In Theorizer's
  released export, 195 of 14,343 cited evidence links point to no evidence record.
- **Latest test:** CodeScientist's released experiments, each report compared with
  its own results files, code and logs. What I found is in
  [docs/codescientist-reviewer/REPORT.md](docs/codescientist-reviewer/REPORT.md).

Part of [The Consilience](https://theconsilience.io), a scientific AI verifier and
cross-field discovery research platform. All public repos:
[github.com/Anuja-Khatri](https://github.com/Anuja-Khatri).

## What I learned by running it on released data

Our own limits come first. A *preregistered* test is one whose hypothesis and
decision rule were committed to git before any scoring.

- **Our tools have real limits.** Two preregistered tests did not support our
  predictions. On SciArena-Eval, answers with more flagged citations did not lose the
  human vote more often (null). On CodeScientist reruns, runs our audit flagged agreed
  more with their reruns, not less (not significant). A third test could not be run.
  On a hand-checked sample, only about half of our number flags were real.
- **Theorizer's released export.** 195 of 14,343 cited evidence links (1.36%) point to
  a record that is not in the export. We could not tell why, and it may be a packaging
  detail.
- **CodeScientist's released experiments.** In two accepted discoveries, a reported
  standard deviation (15.8%) does not appear in the run's output (recomputed, 16.2%),
  and one write-up uses "significantly" without a printed test. The rules for this set
  were written while looking at these data (label: dev).
- **DiscoveryBench.** A Benjamini-Hochberg correction cut chance hits among unrelated
  distractor columns from 7.43% to 2.74% of tests; with the target shuffled, the share
  of tasks with any hit fell from 73.25% to 3.82%.

Every number, with its value, 95% interval, n, label and source, is in
[docs/RESULTS.md](docs/RESULTS.md) and the full table
[docs/tables/results.md](docs/tables/results.md). The CodeScientist write-up is in
[docs/codescientist-reviewer/REPORT.md](docs/codescientist-reviewer/REPORT.md), with
its numbers in [NUMBERS.md](docs/codescientist-reviewer/NUMBERS.md). What these do not
show is in [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## How to read the results

Each result carries a label: **held-out** (preregistered by commit before scoring),
**dev** (the rules were written knowing these data, so it shows fit, not
generalisation), **synthetic** (planted or generated data, true by construction),
**descriptive** (a measured rate, no hypothesis) and **exploratory** (computed and
reported, not decision-bearing). The numbers render from
[`results/registry.json`](results/registry.json), with the preregistrations in
[`prereg/`](prereg).

## Data

Nothing from Ai2 is redistributed here beyond short excerpts quoted as receipts.
Sources, licences and citations are in [NOTICE](NOTICE).

## AI assistance

The code and text in this repository were written with an AI coding assistant under
Anuja Khatri's direction. No claim is made that any file was hand-written,
hand-labelled or hand-checked by a person except where a person is named as having
reviewed it.

## License

Copyright (c) 2026 Anuja Khatri. All rights reserved. Earlier versions were released
under their stated licences; those releases are unchanged. For permission, contact
anuja@theconsilience.io.
