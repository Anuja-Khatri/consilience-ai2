# Receipt: `actionoutcometrackingcopy1-20250204-171300`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-172450`
- Plan record: `data/all-experiments.json#experiment_list[105]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 16 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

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
| C3-N | 10  (line 16) | reconciles |
| C3-N | 10 episodes (line 31) | reconciles |
| C3-N | 10 episodes (line 73) | reconciles |
| C3-N | 50 episodes (line 88) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-172450/main.py` | `f16b838ff681dad5` |
| `modal-python-20250204-172450/modal-output/stdout.python.txt` | `da72e60244697aea` |
| `modal-python-20250204-172450/modal-output/log.json` | `763f9878c1517ffb` |
| `modal-python-20250204-172450/modal-output/results.json` | `459263a8a2b2a21a` |
| `modal-python-20250204-172450/modal-output/llm-proxy/experiment-llm-usage.json` | `0d11d32f390d63ec` |
| `report/report.tex` | `74e45fd0a61aacd4` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
