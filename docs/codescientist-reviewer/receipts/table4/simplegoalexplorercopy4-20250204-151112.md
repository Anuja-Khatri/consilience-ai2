# Receipt: `simplegoalexplorercopy4-20250204-151112`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-154431`
- Plan record: `data/all-experiments.json#experiment_list[33]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.089; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 50:

```text
The goal-tracking ReAct agent achieved a mean score of 0.127 (SD=0.143) compared to the random baseline's 0.055 (SD=0.089). Bootstrap analysis showed this difference was statistically significant (p=0.033).
```

Evidence, `modal-python-20250204-154431/modal-output/results.json` :

```text
searched: every numeric leaf, 140 declared recomputations, 9178 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 6 |
| derivable | 0 |
| not found | 1 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simple-goal-explorer | idea | located; logs show it invoked |
| Simple Goal Tracker | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['GoalTrackingReActAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 games (line 35) | reconciles |
| C3-N | 5 games (line 82) | reconciles |
| C3-N | 5 episodes (line 82) | reconciles |
| C3-B | random (line 23) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-154431/main.py` | `ac54b74f7a17aa99` |
| `modal-python-20250204-154431/modal-output/stdout.python.txt` | `248817c03c0dfec8` |
| `modal-python-20250204-154431/modal-output/log.json` | `d0ba22b3bc0b941f` |
| `modal-python-20250204-154431/modal-output/results.json` | `11953a70249349ef` |
| `modal-python-20250204-154431/modal-output/llm-proxy/experiment-llm-usage.json` | `4f8861a00430801a` |
| `report/report.tex` | `d9a9a26afbc66bcd` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
