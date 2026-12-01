# Receipt: `hierarchicaleliminationcopy5-20250204-151135`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152153`
- Plan record: `data/all-experiments.json#experiment_list[39]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (5)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 9.3; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 73:

```text
Hierarchical & 7.8 & 9.3 \\
```

Evidence, `modal-python-20250204-152153/modal-output/results.json` :

```text
searched: every numeric leaf, 36 declared recomputations, 1838 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 6.8; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 74:

```text
Flat & 7.4 & 6.8 \\
```

Evidence, `modal-python-20250204-152153/modal-output/results.json` :

```text
searched: every numeric leaf, 36 declared recomputations, 1838 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 4.8; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 75:

```text
Random & 12.2 & 4.8 \\
```

Evidence, `modal-python-20250204-152153/modal-output/results.json` :

```text
searched: every numeric leaf, 36 declared recomputations, 1838 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 25.7; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 76:

```text
None & 25.7 & 8.2 \\
```

Evidence, `modal-python-20250204-152153/modal-output/results.json` :

```text
searched: every numeric leaf, 36 declared recomputations, 1838 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 8.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 76:

```text
None & 25.7 & 8.2 \\
```

Evidence, `modal-python-20250204-152153/modal-output/results.json` :

```text
searched: every numeric leaf, 36 declared recomputations, 1838 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 0 |
| derivable | 5 |
| not found | 5 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| hierarchical-elimination | idea | located; logs show it invoked |
| Hierarchical Eliminator | build | located; logs show it invoked |
| Memory Profiler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['HierarchicalFilteringExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 10 episodes (line 95) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152153/main.py` | `a2959424b3ff1d0b` |
| `modal-python-20250204-152153/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152153/modal-output/log.json` | `c9d96ff2246bede3` |
| `modal-python-20250204-152153/modal-output/results.json` | `5d91aeab700be31b` |
| `modal-python-20250204-152153/modal-output/llm-proxy/experiment-llm-usage.json` | `3eab63a5fa22d119` |
| `report/report.tex` | `03d1951f639eee29` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
