# Receipt: `cookinggraphexplorercopy4-20250204-164020`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-165453`
- Plan record: `data/all-experiments.json#experiment_list[83]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 9 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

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
| C3-N | 25 episodes (line 28) | reconciles |
| C3-N | 25 episodes (line 44) | reconciles |
| C3-N | 25 episodes (line 98) | reconciles |
| C3-B | random (line 28) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-165453/main.py` | `718569738aabe1e6` |
| `modal-python-20250204-165453/modal-output/stdout.python.txt` | `351aee81bedd3a1a` |
| `modal-python-20250204-165453/modal-output/log.json` | `e60439920d58fb3f` |
| `modal-python-20250204-165453/modal-output/results.json` | `d4d49cb0784b0962` |
| `modal-python-20250204-165453/modal-output/llm-proxy/experiment-llm-usage.json` | `cffd6856f2b6ec33` |
| `report/report.tex` | `1ae65ce36222d29e` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
