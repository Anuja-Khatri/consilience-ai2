# Receipt: `actionoutcometrackingcopy4-20250204-171655`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-173718`
- Plan record: `data/all-experiments.json#experiment_list[108]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 5 |
| derivable | 2 |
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
| Action History | build | not located (no top-level definition shares a name stem) |
| Error Handler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ReActWithTrackingAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 46) | reconciles |
| C3-N | 10 episodes (line 89) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-173718/main.py` | `446d1020246806eb` |
| `modal-python-20250204-173718/modal-output/stdout.python.txt` | `138a82233e72b3ed` |
| `modal-python-20250204-173718/modal-output/log.json` | `52698b49bf27e6ab` |
| `modal-python-20250204-173718/modal-output/results.json` | `2409f8499bd90b93` |
| `modal-python-20250204-173718/modal-output/llm-proxy/experiment-llm-usage.json` | `23962b27bd6a31b1` |
| `report/report.tex` | `b3c4670915bc001a` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
