# Findings: outputs of AI research agents released by Ai2

Every result carries a label:

- **held-out:** the hypothesis and the decision rule were committed before any scoring.
- **dev:** the checks were written knowing these data. It shows fit, not generalisation.
- **descriptive:** a measured rate or count, with no hypothesis.
- **synthetic:** generated data, true by construction.
- **exploratory:** computed and reported, not decision bearing.

Intervals are 95 percent.

## Theorizer's released export (descriptive)

Theorizer generates scientific theories and laws from the literature, each citing evidence.

| Measure | Value | n |
|---|---|---|
| Cited evidence links that resolve to no record in the export | **195 of 14,343 (1.36%, 1.18% to 1.56%)** | 14,343 links |
| Theories with at least one such link | 0.52% (0.25% to 1.08%) | 1,338 theories |
| Laws with an empty scope or an empty evidence list | 0.88% (0.64% to 1.22%) | 4,187 laws |
| Laws stating a number that is absent from their cited records | 37.78% (35.62% to 40.0%) | 1,887 laws |
| ... when laws were written as quantitative predictions | 84.62% | 839 laws |
| ... when laws were written for accuracy | 0.29% | 1,048 laws |

The cause of the 195 unresolved links is unknown, and it may be a packaging detail. A hand check of a sample of number flags found 54% of them real (n = 50, dev), so read the 37.78% as flags, not confirmed mismatches.

## SciArena-Eval: do flagged citations lose the human vote? (held-out)

About 2.8% of 31,819 resolved inline citations were flagged. The preregistered test asked whether the answer with more flagged citations per citation loses the human vote more often. It lost in **50.09% of 569 votes** (45.9% to 54.27%, exact sign test p = 1.0). **Null.**

## CodeScientist's released experiments

**Preregistered test (held-out).** Do runs that get flagged agree less with reruns of the same idea? Flagged runs agreed more, not less: mean agreement 0.4408 for flagged runs against 0.3433 for the others (80 runs, 38 flagged, permutation p = 0.0845). **Not supported**, and the difference points the other way.

A second preregistered test, on the 13 runs not used before, could not be run: too few runs fell in each group.

**The 19 Table 4 discoveries (dev).** In the accepted discoveries:
- discovery 5 reports a standard deviation of 15.8% that does not appear in the run's output; recomputed from the run, it is 16.2% (sample) or 16.0% (population);
- discovery 3 says "significantly" without a printed test;
- discovery 2's idea has 2 supporting and 2 refuting reruns.

3 of the 6 accepted discoveries carried a flag at error level, so flags on accepted work are frequent and need a person to read them.

**Reproduction (descriptive).** Across 65 pairs of an original run and a rerun (24 ideas), the numbers needed to compare them were recoverable in both runs for 36.92% of pairs. 61 of 65 pairs stayed inconclusive, mostly for lack of numbers or too few episodes.

## DiscoveryBench: chance hits (descriptive and synthetic)

- A Benjamini–Hochberg correction cut hits among unrelated distractor columns from **7.43% to 2.74%** of 4,456 tests.
- With the target shuffled, so every hit is false by construction, the share of tasks with any hit fell from **73.25% to 3.82%** (157 tasks).

## What these results do not show

- Two of the three preregistered tests did not support the prediction, and the third could not be run. The checks have real limits.
- The hand check of flags had one reader, the person who wrote the checks, so it is labelled dev.
- A flag means a person may want to look. It does not mean the work is wrong.
- Nothing here judges the science in the theories or experiments.
