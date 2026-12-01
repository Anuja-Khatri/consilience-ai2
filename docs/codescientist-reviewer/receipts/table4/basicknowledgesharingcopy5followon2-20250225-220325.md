# Receipt: `basicknowledgesharingcopy5followon2-20250225-220325`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250225-221441`
- Plan record: `data/all-experiments.json#experiment_list[545]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 8 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 2 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | not called in code |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| basic-knowledge-sharing | idea | located; logs show it invoked |
| Knowledge sharing protocol | build | located; logs show it invoked |
| Task environment | build | not located (no top-level definition shares a name stem) |
| Data storage | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 40 episodes (line 23) | reconciles |
| C3-N | 40 episodes (line 45) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250225-221441/main.py` | `5407b04af32e308f` |
| `modal-python-20250225-221441/modal-output/stdout.python.txt` | `ea103a4cd501b902` |
| `modal-python-20250225-221441/modal-output/log.json` | `175ecfcbce577c38` |
| `modal-python-20250225-221441/modal-output/results.json` | `7369a9ea9aa3a8a6` |
| `modal-python-20250225-221441/modal-output/llm-proxy/experiment-llm-usage.json` | `9c261f9a39ef415f` |
| `report/report.tex` | `004c6ccd318fa121` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
