# Receipt: `reactivegraphconfidencecopy5-20250204-162230`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-164333`
- Plan record: `data/all-experiments.json#experiment_list[74]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 7 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ReAct Agent Example | codeblock | no identifiers defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| reactive-graph-confidence | idea | located; logs show it invoked |
| Simple graph tracker | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['GraphBuilder', 'BaselineGraphBuilder', 'ConfidenceGraphBuilder']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 42) | reconciles |
| C3-N | 10 episodes (line 80) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-164333/main.py` | `6e6d29c604b5c91c` |
| `modal-python-20250204-164333/modal-output/stdout.python.txt` | `d1af6badc46c0ab7` |
| `modal-python-20250204-164333/modal-output/log.json` | `f2187d137ff2dc8c` |
| `modal-python-20250204-164333/modal-output/results.json` | `a32188eaffebd889` |
| `modal-python-20250204-164333/modal-output/llm-proxy/experiment-llm-usage.json` | `99e552d2ee3d060b` |
| `report/report.tex` | `bc91f5f56fbf7368` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
