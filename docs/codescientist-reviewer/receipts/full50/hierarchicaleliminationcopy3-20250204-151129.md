# Receipt: `hierarchicaleliminationcopy3-20250204-151129`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152315`
- Plan record: `data/all-experiments.json#experiment_list[37]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 13 |
| precision | 7 |
| derivable | 2 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| hierarchical-elimination | idea | located; logs show it invoked |
| Hierarchical Eliminator | build | located; logs show it invoked |
| Memory Profiler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['HierarchicalFilteringExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 17) | reconciles |
| C3-N | 10 episodes (line 84) | reconciles |
| C3-N | 50 episodes (line 94) | planned or future statement (skipped) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152315/main.py` | `58fd81f62759e19b` |
| `modal-python-20250204-152315/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152315/modal-output/log.json` | `1963b8b6877a4542` |
| `modal-python-20250204-152315/modal-output/results.json` | `d4af687f655f25de` |
| `modal-python-20250204-152315/modal-output/llm-proxy/experiment-llm-usage.json` | `4fd497a8ffd51552` |
| `report/report.tex` | `5b4ba8124ae3f279` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
