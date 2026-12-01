# Receipt: `actionoutcometrackingcopy2-20250204-171307`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-172734`
- Plan record: `data/all-experiments.json#experiment_list[106]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 18 |
| precision | 0 |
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
| C3-N | 10 episodes (line 46) | reconciles |
| C3-N | 10 episodes (line 96) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-172734/main.py` | `f772119f9fc3d628` |
| `modal-python-20250204-172734/modal-output/stdout.python.txt` | `aeff4f95b3362d2f` |
| `modal-python-20250204-172734/modal-output/log.json` | `504b3654687124f4` |
| `modal-python-20250204-172734/modal-output/results.json` | `6de78ecaceade05c` |
| `modal-python-20250204-172734/modal-output/llm-proxy/experiment-llm-usage.json` | `83822f5a4a344f22` |
| `report/report.tex` | `3a6a084e16178555` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
