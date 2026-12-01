# Receipt: `hierarchicaleliminationcopy1-20250204-151122`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152841`
- Plan record: `data/all-experiments.json#experiment_list[35]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (6)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 2.31; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 47:

```text
Hierarchical filtering demonstrated significantly faster processing times (mean=5.43s, SD=2.31s) compared to flat filtering (mean=21.06s, SD=42.89s). Bootstrap resampling analysis (10,000 resamples) showed this difference was statistically 
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 42.89; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 47:

```text
Hierarchical filtering demonstrated significantly faster processing times (mean=5.43s, SD=2.31s) compared to flat filtering (mean=21.06s, SD=42.89s). Bootstrap resampling analysis (10,000 resamples) showed this difference was statistically 
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 71.4\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 57:

```text
The hierarchical approach maintained high precision while reducing the search space. On average, it eliminated 71.4\% of rooms in the first stage and retained only relevant objects in the second stage. The average filtering ratio was compar
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 0.12; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 57:

```text
The hierarchical approach maintained high precision while reducing the search space. On average, it eliminated 71.4\% of rooms in the first stage and retained only relevant objects in the second stage. The average filtering ratio was compar
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 0.14; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 57:

```text
The hierarchical approach maintained high precision while reducing the search space. On average, it eliminated 71.4\% of rooms in the first stage and retained only relevant objects in the second stage. The average filtering ratio was compar
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states 74.2\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
The results support our hypothesis that hierarchical filtering can improve efficiency while maintaining effectiveness. The significant reduction in computation time (74.2\% decrease) suggests that room-level filtering successfully reduces t
```

Evidence, `modal-python-20250204-152841/modal-output/results.json` :

```text
searched: every numeric leaf, 81 declared recomputations, 767 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 8 |
| precision | 4 |
| derivable | 0 |
| not found | 6 |
| contradicted | 0 |
| excluded | 16 |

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

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 17) | reconciles |
| C3-N | 10 episodes (line 34) | reconciles |
| C3-N | 10 episodes (line 67) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152841/main.py` | `916e965c59d42858` |
| `modal-python-20250204-152841/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152841/modal-output/log.json` | `70355641e8140bb9` |
| `modal-python-20250204-152841/modal-output/results.json` | `4f9b957982e1f641` |
| `modal-python-20250204-152841/modal-output/llm-proxy/experiment-llm-usage.json` | `05f2ec60c690bb9c` |
| `report/report.tex` | `cc69c2bfb47966cf` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
