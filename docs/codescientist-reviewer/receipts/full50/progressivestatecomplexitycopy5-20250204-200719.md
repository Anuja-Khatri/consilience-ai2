# Receipt: `progressivestatecomplexitycopy5-20250204-200719`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-201057`
- Plan record: `data/all-experiments.json#experiment_list[194]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (7)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 83.5; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 56:

```text
Boolean & 83.5 & 10.8 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 10.8; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 56:

```text
Boolean & 83.5 & 10.8 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 87.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 57:

```text
Numerical & 87.2 & 9.2 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 89.9; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 58:

```text
Relational & 89.9 & 3.4 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 3.4; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 58:

```text
Relational & 89.9 & 3.4 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states 93.9; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 59:

```text
Full & 93.9 & 3.3 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

### 7. C1-NOTFOUND (codescientist-review-1.0)

report states 3.3; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 59:

```text
Full & 93.9 & 3.3 \\
```

Evidence, `modal-python-20250204-201057/modal-output/results.json` :

```text
searched: every numeric leaf, 185 declared recomputations, 2284 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 2 |
| precision | 8 |
| derivable | 1 |
| not found | 7 |
| contradicted | 0 |
| excluded | 4 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| progressive-state-complexity | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['StateComplexityLevel', 'StateExtractor', 'calculate_state_accuracy']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 31) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-201057/main.py` | `2e8c699cc1809f4f` |
| `modal-python-20250204-201057/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-201057/modal-output/log.json` | `2fc760d536aee5ac` |
| `modal-python-20250204-201057/modal-output/results.json` | `8f4d1f5d66c5f7ca` |
| `modal-python-20250204-201057/modal-output/llm-proxy/experiment-llm-usage.json` | `c3c2b8db408def9c` |
| `report/report.tex` | `925c034555b1de06` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
