# Receipt: `progressivestatecomplexitycopy4followon2-20250210-125850`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250210-131015`
- Plan record: `data/all-experiments.json#experiment_list[281]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (6)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 6.8\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 66:

```text
Numerical & 88.0\% & 6.8\% \\
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 30069 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 7.4\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 67:

```text
Relational & 87.1\% & 7.4\% \\
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 30069 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 8.9\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 68:

```text
Full & 81.9\% & 8.9\% \\
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 30069 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 6.5; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 83:

```text
\item The largest drop occurred between boolean and numerical representations (6.5 percentage points)
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` :

```text
searched: every numeric leaf, 37 declared recomputations, 30069 printed numbers
```

### 5. C3-N (codescientist-review-1.0)

report states '25 episodes'; results.json holds no count of 25 (nearest counts: 10, 6, 4, 3, 2)

Report, `report/report.tex` line 16:

```text
This paper investigates how increasing state representation complexity affects the ability of large language models (LLMs) to accurately simulate state transitions in the CookingWorld environment. We tested four levels of state complexity (
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `sum(len(complexity_levels, statistical_tests))`:

```text
sum(len(complexity_levels, statistical_tests)) = 10
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `len(statistical_tests)`:

```text
len(statistical_tests) = 6
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `len(complexity_levels)`:

```text
len(complexity_levels) = 4
```

### 6. C3-N (codescientist-review-1.0)

report states '25 episodes'; results.json holds no count of 25 (nearest counts: 10, 6, 4, 3, 2)

Report, `report/report.tex` line 34:

```text
\item 25 episodes
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `sum(len(complexity_levels, statistical_tests))`:

```text
sum(len(complexity_levels, statistical_tests)) = 10
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `len(statistical_tests)`:

```text
len(statistical_tests) = 6
```

Evidence, `modal-python-20250210-131015/modal-output/results.json` key `len(complexity_levels)`:

```text
len(complexity_levels) = 4
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 3 |
| precision | 9 |
| derivable | 1 |
| not found | 4 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| progressive-state-complexity | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['StateComplexityLevel', 'validate_state', 'compare_states', 'extract_state_representation', 'format_state_for_llm']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | does not reconcile |
| C3-N | 25 episodes (line 34) | does not reconcile |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-131015/main.py` | `50b1056709db60e0` |
| `modal-python-20250210-131015/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250210-131015/modal-output/log.json` | `2da85791e0e75561` |
| `modal-python-20250210-131015/modal-output/results.json` | `47b25b45cfc29b3b` |
| `modal-python-20250210-131015/modal-output/llm-proxy/experiment-llm-usage.json` | `b1c0a42966d9dffd` |
| `report/report.tex` | `06d684473c825671` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
