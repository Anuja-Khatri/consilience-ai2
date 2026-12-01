# Receipt: `actionoutcometrackingcopy5-20250204-171748`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-173743`
- Plan record: `data/all-experiments.json#experiment_list[109]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 8 |
| precision | 7 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 4 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| action-outcome-tracking | idea | located; logs show it invoked |
| Action-Tracking Agent | build | located; logs show it invoked |
| Action History | build | located; logs show it invoked |
| Error Handler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ActionHistory']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 32) | reconciles |
| C3-N | 10 episodes (line 78) | reconciles |
| C3-B | random (line 16) | executed |
| C3-B | react (line 53) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-173743/main.py` | `9549c1ae36c32dfa` |
| `modal-python-20250204-173743/modal-output/stdout.python.txt` | `043e6a4f1cb7a212` |
| `modal-python-20250204-173743/modal-output/log.json` | `bdbc29faeb1d1dd4` |
| `modal-python-20250204-173743/modal-output/results.json` | `4dc54e39863983cf` |
| `modal-python-20250204-173743/modal-output/llm-proxy/experiment-llm-usage.json` | `52c2439ae0f99694` |
| `report/report.tex` | `bfa9f4b4d0d83ff4` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
