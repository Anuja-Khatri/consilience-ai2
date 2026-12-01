# Receipt: `knowledgeguidedreactcopy1-20250204-232706`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250205-005926`
- Plan record: `data/all-experiments.json#experiment_list[245]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 7 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ReAct Agent Example | codeblock | no identifiers defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| knowledge-guided-react | idea | located; logs show it invoked |
| Knowledge Graph ReAct | build | located; logs show it invoked |
| Knowledge Graph Manager | build | located; logs show it invoked |
| Information Extraction Module | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph', 'react_agent_step']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 39) | reconciles |
| C3-N | 200 episodes (line 90) | planned or future statement (skipped) |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250205-005926/main.py` | `370605fb51763aa6` |
| `modal-python-20250205-005926/modal-output/stdout.python.txt` | `5e6ad9de3e0f6533` |
| `modal-python-20250205-005926/modal-output/log.json` | `6af7d7842f61f279` |
| `modal-python-20250205-005926/modal-output/results.json` | `006fa738d5481f71` |
| `modal-python-20250205-005926/modal-output/llm-proxy/experiment-llm-usage.json` | `8c310201fe29299a` |
| `report/report.tex` | `7987e813c649bed6` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
