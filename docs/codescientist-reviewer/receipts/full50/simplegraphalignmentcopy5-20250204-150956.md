# Receipt: `simplegraphalignmentcopy5-20250204-150956`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152601`
- Plan record: `data/all-experiments.json#experiment_list[9]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 7 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| simple-graph-alignment | idea | located; logs show it invoked |
| State Collector | build | not located (no top-level definition shares a name stem) |
| Similarity Calculator | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['create_graph_from_observation', 'save_graph_as_dot', 'compute_similarity_metrics']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 10 episodes (line 28) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152601/main.py` | `ae614d07f9790814` |
| `modal-python-20250204-152601/modal-output/log.json` | `60b55db492b7502b` |
| `modal-python-20250204-152601/modal-output/results.json` | `1900776788ca1d0d` |
| `modal-python-20250204-152601/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `38fb716b305237f8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
