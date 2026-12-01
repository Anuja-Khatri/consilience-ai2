# Receipt: `actionoutcometrackingcopy3-20250204-171345`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-184453`
- Plan record: `data/all-experiments.json#experiment_list[107]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.019; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 69:

```text
\item Mean difference: 0.019
```

Evidence, `modal-python-20250204-184453/modal-output/results.json` :

```text
searched: every numeric leaf, 121 declared recomputations, 4751 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 5 |
| derivable | 1 |
| not found | 1 |
| contradicted | 0 |
| excluded | 4 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| action-outcome-tracking | idea | located; logs show it invoked |
| Action-Tracking Agent | build | located; logs show it invoked |
| Action History | build | located; logs show it invoked |
| Error Handler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ActionHistory']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 36) | reconciles |
| C3-N | 10 episodes (line 54) | reconciles |
| C3-N | 10 episodes (line 83) | reconciles |
| C3-B | random (line 16) | executed |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-184453/main.py` | `8d856c9ffc910b0c` |
| `modal-python-20250204-184453/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-184453/modal-output/log.json` | `12aea79306ff3beb` |
| `modal-python-20250204-184453/modal-output/results.json` | `2d46cae7a0d74574` |
| `modal-python-20250204-184453/modal-output/llm-proxy/experiment-llm-usage.json` | `18b0c65fd6fe31c5` |
| `report/report.tex` | `ba167cb98799d1cc` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
