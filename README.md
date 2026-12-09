# Outputs of AI research agents, checked on data Ai2 released

Consilience is a verifier for AI generated scientific claims. This repository publishes the results of checking the outputs of AI research agents on data that Ai2 and its collaborators released openly: Theorizer's export, SciArena-Eval, CodeScientist's experiments and DiscoveryBench.

**Independent work, not affiliated with or endorsed by the Allen Institute for AI (Ai2).**

Research agents write fluent reports full of citations and numbers. Checking them by hand does not scale.

## Results at a glance

- **Theorizer's export.** 195 of 14,343 cited evidence links (1.36%) point to a record that is not in the export. The cause is unknown and may be a packaging detail.
- **CodeScientist's accepted discoveries.** One reports a standard deviation (15.8%) that does not appear in the run's output; recomputed, it is 16.2%. Another says "significantly" without a printed test.
- **DiscoveryBench.** A standard multiple testing correction cut chance hits among unrelated columns from 7.43% to 2.74% of tests. With the target shuffled, the share of tasks with any hit fell from 73.25% to 3.82%.
- **The limits come first.** Two preregistered tests did not support their predictions. On SciArena-Eval, answers with more flagged citations did not lose the human vote more often (null, 569 votes). On CodeScientist reruns, flagged runs agreed more with their reruns, not less (not significant). A third test could not be run. On a hand checked sample, about half of the number flags were real.

Every number, with its n, interval and label: [`results/FINDINGS.md`](results/FINDINGS.md).

## What this does not show

- A flag means a person may want to look. It does not mean the work is wrong.
- Results labelled dev come from checks written knowing these data. They show fit, not generalisation.
- Nothing here judges the science in the theories or experiments.

## Credit

The data checked here was released by Ai2 and its collaborators. None of it is redistributed here.
- **CodeScientist:** Jansen, Tafjord, Radensky, Siangliulue, Hope, Dalvi Mishra, Majumder, Weld and Clark, Findings of ACL 2025, arXiv 2503.22708. Apache License 2.0.
- **Theorizer:** Jansen, Clark, Downey and Weld, ACL 2026, arXiv 2601.16282. Apache License 2.0.
- **SciArena-Eval, DiscoveryBench and asta-plugins:** released by Ai2 and collaborators under their stated licences.

The CodeScientist paper already points out that a generated report can differ from what the code does. This work is a small follow-up to that observation, and corrections are welcome.

## Licence

Copyright (c) 2026 Anuja Khatri. All rights reserved. See [`LICENSE`](LICENSE).

Built with an AI coding assistant under the direction of Anuja Khatri, who reviewed and confirmed each decision.

Part of [Consilience](https://theconsilience.io), a verifier for AI generated scientific claims.
