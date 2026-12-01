# Receipt: `progressivestatecomplexitycopy3-20250204-200217`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-201824`
- Plan record: `data/all-experiments.json#experiment_list[192]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (6)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 80.82; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 59:

```text
Boolean & 80.82 \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 81.07; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 60:

```text
Numerical & 81.07 \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 82.40; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 61:

```text
Relational & 82.40 \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 76.52; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
Full & 76.52 \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states +1.58; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 76:

```text
Relational vs Boolean & +1.58 & 0.039 & Yes \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states -4.30; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 77:

```text
Full vs Boolean & -4.30 & 1.000 & No \\
```

Evidence, `modal-python-20250204-201824/modal-output/results.json` :

```text
searched: every numeric leaf, 28 declared recomputations, 20904 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 4 |
| derivable | 1 |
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

Action data flow (C2-ACT): applies; components reaching the action: ['StateComplexityExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 10 episodes (line 34) | reconciles |
| C3-N | 10 episodes (line 101) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-201824/main.py` | `b38ddf3bea1f09fb` |
| `modal-python-20250204-201824/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-201824/modal-output/log.json` | `e1357d6589e4b13b` |
| `modal-python-20250204-201824/modal-output/results.json` | `2bbdb7647a1da45a` |
| `modal-python-20250204-201824/modal-output/llm-proxy/experiment-llm-usage.json` | `66b3dc5eb1e39e11` |
| `report/report.tex` | `6c45858964a6aceb` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
