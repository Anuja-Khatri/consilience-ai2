# Receipt: `failurepatternlearningcopy1-20250204-170354`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-172123`
- Plan record: `data/all-experiments.json#experiment_list[100]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| failure-pattern-learning | idea | located; logs show it invoked |
| Failure database | build | located; logs show it invoked |
| Pattern matcher | build | not located (no top-level definition shares a name stem) |
| Modified ReAct agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['FailureMemory', 'ReActAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 10 episodes (line 40) | reconciles |
| C3-N | 30 episodes (line 97) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-172123/main.py` | `90bea014b4470844` |
| `modal-python-20250204-172123/modal-output/stdout.python.txt` | `680214ba609ff005` |
| `modal-python-20250204-172123/modal-output/log.json` | `c4534b85af42ee97` |
| `modal-python-20250204-172123/modal-output/results.json` | `c5dd71d0021391e4` |
| `modal-python-20250204-172123/modal-output/llm-proxy/experiment-llm-usage.json` | `179c0ca4817d0619` |
| `report/report.tex` | `92c9815292485553` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
