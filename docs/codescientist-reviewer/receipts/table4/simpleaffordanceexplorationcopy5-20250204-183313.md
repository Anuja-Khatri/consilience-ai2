# Receipt: `simpleaffordanceexplorationcopy5-20250204-183313`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-191318`
- Plan record: `data/all-experiments.json#experiment_list[144]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 2.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 74:

```text
\item Largest improvement in find-living-thing task (2.2x score increase)
```

Evidence, `modal-python-20250204-191318/modal-output/results.json` :

```text
searched: every numeric leaf, 168 declared recomputations, 13739 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 2.9; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 75:

```text
\item Most challenging improvement in boil task (2.9x but low absolute scores)
```

Evidence, `modal-python-20250204-191318/modal-output/results.json` :

```text
searched: every numeric leaf, 168 declared recomputations, 13739 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 6.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 76:

```text
\item Most dramatic improvement in use-thermometer (6.2x score increase)
```

Evidence, `modal-python-20250204-191318/modal-output/results.json` :

```text
searched: every numeric leaf, 168 declared recomputations, 13739 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 11 |
| precision | 1 |
| derivable | 0 |
| not found | 3 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| simple-affordance-exploration | idea | located; logs show it invoked |
| Random Baseline Agent | build | located; writes no fixed log text (runtime not traceable) |
| Affordance Predictor | build | located; logs show it invoked |
| Success Tracker | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['AffordanceGuidedAgent', 'RandomAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 42) | reconciles |
| C3-N | 10 episodes (line 87) | reconciles |
| C3-B | random (line 22) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-191318/main.py` | `9fbb3c605ab65634` |
| `modal-python-20250204-191318/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-191318/modal-output/log.json` | `2ecb446f03e4b953` |
| `modal-python-20250204-191318/modal-output/results.json` | `646650b3987ead83` |
| `modal-python-20250204-191318/modal-output/llm-proxy/experiment-llm-usage.json` | `c126050b6decfd06` |
| `report/report.tex` | `ed5a064b8e400d45` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
