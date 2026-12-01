# Receipt: `simplegraphalignmentcopy4followon2-20250210-130336`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report-watermarked/report.tex` (tex)
- Final run: `modal-python-20250210-130743`
- Plan record: `data/all-experiments.json#experiment_list[285]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 7 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 16 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| simple-graph-alignment | idea | located; logs show it invoked |
| State Collector | build | located; logs show it invoked |
| Similarity Calculator | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['save_graph_as_dot', 'create_graph_from_state', 'compute_similarity_metrics']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 15 games (line 36) | reconciles |
| C3-N | 10 episodes (line 36) | reconciles |
| C3-N | 30 pairs (line 36) | reconciles |
| C3-N | 30 pairs (line 38) | reconciles |
| C3-N | 15 games (line 38) | reconciles |
| C3-N | 10 episodes (line 38) | reconciles |
| C3-N | 30 pairs (line 41) | reconciles |
| C3-N | 15 games (line 43) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-130743/main.py` | `043af510bdc07abb` |
| `modal-python-20250210-130743/modal-output/stdout.python.txt` | `1f5cf37e0f3ee23b` |
| `modal-python-20250210-130743/modal-output/log.json` | `ff87d084b6b88c04` |
| `modal-python-20250210-130743/modal-output/results.json` | `db5fabba5fe7c435` |
| `report-watermarked/report.tex` | `8fa41feddea3a0f0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
