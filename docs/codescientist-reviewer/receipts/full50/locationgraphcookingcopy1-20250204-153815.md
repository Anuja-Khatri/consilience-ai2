# Receipt: `locationgraphcookingcopy1-20250204-153815`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-155332`
- Plan record: `data/all-experiments.json#experiment_list[55]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (8)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.284; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 60:

```text
Mean Score & 0.284 & 0.401 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.401; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 60:

```text
Mean Score & 0.284 & 0.401 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 25.32; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
Mean Steps (all episodes) & 25.32 & 18.36 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 18.36; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
Mean Steps (all episodes) & 25.32 & 18.36 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 1.72; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 63:

```text
Mean Unique Locations & 1.72 & 1.64 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states 1.64; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 63:

```text
Mean Unique Locations & 1.72 & 1.64 \\
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 7. C1-NOTFOUND (codescientist-review-1.0)

report states 0.401; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 80:

```text
\item 41\% higher mean score (0.401 vs 0.284)
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

### 8. C1-NOTFOUND (codescientist-review-1.0)

report states 0.284; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 80:

```text
\item 41\% higher mean score (0.401 vs 0.284)
```

Evidence, `modal-python-20250204-155332/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 2990 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 0 |
| derivable | 0 |
| not found | 8 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| location-graph-cooking | idea | located; logs show it invoked |
| Location tracking agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['LocationGraph']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 40) | reconciles |
| C3-N | 25 episodes (line 93) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-155332/main.py` | `97110b044d09f327` |
| `modal-python-20250204-155332/modal-output/stdout.python.txt` | `ab94a37e5e62f46b` |
| `modal-python-20250204-155332/modal-output/log.json` | `ada31cddf9686362` |
| `modal-python-20250204-155332/modal-output/results.json` | `44160358ac2b5ea1` |
| `modal-python-20250204-155332/modal-output/llm-proxy/experiment-llm-usage.json` | `8726fb0186252c6f` |
| `report/report.tex` | `e2083beec4851767` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
