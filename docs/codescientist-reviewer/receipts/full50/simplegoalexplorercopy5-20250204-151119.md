# Receipt: `simplegoalexplorercopy5-20250204-151119`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152227`
- Plan record: `data/all-experiments.json#experiment_list[34]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.127; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 47:

```text
Goal-Tracking ReAct & 0.198 & 0.127 \\
```

Evidence, `modal-python-20250204-152227/modal-output/results.json` :

```text
searched: every numeric leaf, 69 declared recomputations, 3728 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.089; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 48:

```text
Random Baseline & 0.074 & 0.089 \\
```

Evidence, `modal-python-20250204-152227/modal-output/results.json` :

```text
searched: every numeric leaf, 69 declared recomputations, 3728 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 7 |
| precision | 6 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 10 |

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
| C3-N | 5 games (line 28) | reconciles |
| C3-N | 5 episodes (line 28) | reconciles |
| C3-N | 25 episodes (line 28) | reconciles |
| C3-N | 25 episodes (line 51) | reconciles |
| C3-N | 25 episodes (line 83) | reconciles |
| C3-B | random (line 17) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152227/main.py` | `5f25242902d810b3` |
| `modal-python-20250204-152227/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152227/modal-output/log.json` | `5a6cd19776ac8e08` |
| `modal-python-20250204-152227/modal-output/results.json` | `83a407dd21038da4` |
| `modal-python-20250204-152227/modal-output/llm-proxy/experiment-llm-usage.json` | `a3079b0a2093caff` |
| `report/report.tex` | `a29bac36753bab85` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
