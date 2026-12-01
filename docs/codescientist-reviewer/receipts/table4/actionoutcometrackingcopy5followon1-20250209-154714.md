# Receipt: `actionoutcometrackingcopy5followon1-20250209-154714`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250209-160242`
- Plan record: `data/all-experiments.json#experiment_list[252]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 7 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 4 |

## C2 component usage

| component | kind | status |
|---|---|---|
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| action-outcome-tracking | idea | located; logs show it invoked |
| Action-Tracking Agent | build | located; logs show it invoked |
| Action History | build | located; logs show it invoked |
| Error Handler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ActionHistory']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 episodes (line 23) | reconciles |
| C3-N | 50 episodes (line 31) | reconciles |
| C3-B | random (line 23) | executed |
| C3-B | react (line 53) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250209-160242/main.py` | `0f0145e089a81261` |
| `modal-python-20250209-160242/modal-output/stdout.python.txt` | `043e6a4f1cb7a212` |
| `modal-python-20250209-160242/modal-output/log.json` | `b011bb00a56141a3` |
| `modal-python-20250209-160242/modal-output/results.json` | `d885ddaea043d15a` |
| `modal-python-20250209-160242/modal-output/llm-proxy/experiment-llm-usage.json` | `21af7a3f1a5b8510` |
| `report/report.tex` | `e1a11e6f27f2843a` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
