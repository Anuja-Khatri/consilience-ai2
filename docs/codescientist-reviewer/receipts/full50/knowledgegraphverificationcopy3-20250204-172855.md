# Receipt: `knowledgegraphverificationcopy3-20250204-172855`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-183526`
- Plan record: `data/all-experiments.json#experiment_list[112]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 0 |
| derivable | 2 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| knowledge-graph-verification | idea | located; logs show it invoked |
| Random Baseline | build | located; writes no fixed log text (runtime not traceable) |
| Statistical Analysis | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph', 'extract_knowledge_graph', 'verify_triple', 'RandomAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 38) | reconciles |
| C3-N | 10 episodes (line 97) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-183526/main.py` | `3b61c83133520a7d` |
| `modal-python-20250204-183526/modal-output/stdout.python.txt` | `0b0454595454aebc` |
| `modal-python-20250204-183526/modal-output/log.json` | `301d3cb13db5daf1` |
| `modal-python-20250204-183526/modal-output/results.json` | `045a928a49eb915e` |
| `modal-python-20250204-183526/modal-output/llm-proxy/experiment-llm-usage.json` | `da92d3d073a1e472` |
| `report/report.tex` | `a01af33fe4fd59fc` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
