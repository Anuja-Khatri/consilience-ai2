# Receipt: `simplegoalexplorercopy3-20250204-151108`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-153122`
- Plan record: `data/all-experiments.json#experiment_list[32]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.083; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 52:

```text
The goal-tracking agent achieved a mean score of 0.147 (SD=0.083) compared to 0.134 (SD=0.116) for random actions. Bootstrap analysis found no significant difference between conditions (p=0.323).
```

Evidence, `modal-python-20250204-153122/modal-output/results.json` :

```text
searched: every numeric leaf, 60 declared recomputations, 2011 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.116; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 52:

```text
The goal-tracking agent achieved a mean score of 0.147 (SD=0.083) compared to 0.134 (SD=0.116) for random actions. Bootstrap analysis found no significant difference between conditions (p=0.323).
```

Evidence, `modal-python-20250204-153122/modal-output/results.json` :

```text
searched: every numeric leaf, 60 declared recomputations, 2011 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 4 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 15 |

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
| C3-N | 5 games (line 17) | reconciles |
| C3-N | 25 episodes (line 17) | reconciles |
| C3-N | 5 games (line 36) | reconciles |
| C3-N | 5 episodes (line 36) | reconciles |
| C3-N | 25 episodes (line 36) | reconciles |
| C3-N | 25 episodes (line 78) | reconciles |
| C3-B | random (line 17) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-153122/main.py` | `dd22677b4edc9b67` |
| `modal-python-20250204-153122/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-153122/modal-output/log.json` | `1aa6454eb877ace9` |
| `modal-python-20250204-153122/modal-output/results.json` | `b319d0d4fc812505` |
| `modal-python-20250204-153122/modal-output/llm-proxy/experiment-llm-usage.json` | `53cf4a2ba5506b69` |
| `report/report.tex` | `c52a5d5d5873d0d6` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
