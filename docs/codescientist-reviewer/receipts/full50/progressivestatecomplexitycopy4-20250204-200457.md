# Receipt: `progressivestatecomplexitycopy4-20250204-200457`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-221316`
- Plan record: `data/all-experiments.json#experiment_list[193]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (6)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 94.4; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 65:

```text
Boolean & 94.4 \\
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 88.1; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 66:

```text
Numerical & 88.1 \\
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 84.9; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 67:

```text
Relational & 84.9 \\
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 79.0; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 68:

```text
Full & 79.0 \\
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 0.019; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 82:

```text
\item Numerical vs. Relational: p = 0.019
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states 0.002; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 84:

```text
\item Relational vs. Full: p = 0.002
```

Evidence, `modal-python-20250204-221316/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 11570 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 2 |
| derivable | 0 |
| not found | 6 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| progressive-state-complexity | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['StateComplexityLevel', 'validate_state', 'compare_states', 'extract_state_representation', 'format_state_for_llm']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 35) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-221316/main.py` | `92493b0a7a037a8d` |
| `modal-python-20250204-221316/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-221316/modal-output/log.json` | `75803eb4a3197d8b` |
| `modal-python-20250204-221316/modal-output/results.json` | `9903de820231e773` |
| `modal-python-20250204-221316/modal-output/llm-proxy/experiment-llm-usage.json` | `32b510d041feebef` |
| `report/report.tex` | `79069f9f805b182c` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
