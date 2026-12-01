# Receipt: `cookinggraphexplorercopy1-20250204-163356`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-193059`
- Plan record: `data/all-experiments.json#experiment_list[80]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| cooking-graph-explorer | idea | located; logs show it invoked |
| Container Knowledge Agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['ContainerKnowledgeGraph', 'extract_container_relationships', 'ContainerReActAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 33) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-193059/main.py` | `dc2d75153121c7a6` |
| `modal-python-20250204-193059/modal-output/stdout.python.txt` | `b8831587f9c70468` |
| `modal-python-20250204-193059/modal-output/log.json` | `2ab411b90cb1d3d1` |
| `modal-python-20250204-193059/modal-output/results.json` | `26a1301d412f8bac` |
| `modal-python-20250204-193059/modal-output/llm-proxy/experiment-llm-usage.json` | `2a30210a88da9c03` |
| `report/report.tex` | `638b1ae1e631d3a2` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
