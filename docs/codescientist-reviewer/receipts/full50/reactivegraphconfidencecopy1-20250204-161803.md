# Receipt: `reactivegraphconfidencecopy1-20250204-161803`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-162951`
- Plan record: `data/all-experiments.json#experiment_list[70]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (4)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 69.4\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 16:

```text
We present a comparative study of two graph-building agents in the TextWorld CookingWorld environment: a baseline agent that directly updates a knowledge graph based on observations, and an experimental agent that incorporates confidence sc
```

Evidence, `modal-python-20250204-162951/modal-output/results.json` :

```text
searched: every numeric leaf, 47 declared recomputations, 1220 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 61.2\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 16:

```text
We present a comparative study of two graph-building agents in the TextWorld CookingWorld environment: a baseline agent that directly updates a knowledge graph based on observations, and an experimental agent that incorporates confidence sc
```

Evidence, `modal-python-20250204-162951/modal-output/results.json` :

```text
searched: every numeric leaf, 47 declared recomputations, 1220 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 69.4\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 46:

```text
The confidence-based agent achieved a higher overall edge verification rate (69.4\%) compared to the baseline agent (61.2\%). Figure \ref{fig:verification} shows the comparison of verification ratios between agents.
```

Evidence, `modal-python-20250204-162951/modal-output/results.json` :

```text
searched: every numeric leaf, 47 declared recomputations, 1220 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 61.2\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 46:

```text
The confidence-based agent achieved a higher overall edge verification rate (69.4\%) compared to the baseline agent (61.2\%). Figure \ref{fig:verification} shows the comparison of verification ratios between agents.
```

Evidence, `modal-python-20250204-162951/modal-output/results.json` :

```text
searched: every numeric leaf, 47 declared recomputations, 1220 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 8 |
| precision | 2 |
| derivable | 0 |
| not found | 4 |
| contradicted | 0 |
| excluded | 2 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ReAct Agent Example | codeblock | no identifiers defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| reactive-graph-confidence | idea | located; logs show it invoked |
| Simple graph tracker | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['GraphBuildingAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-162951/main.py` | `9e00c481f177742d` |
| `modal-python-20250204-162951/modal-output/stdout.python.txt` | `ef3e9b9aa1eccf4e` |
| `modal-python-20250204-162951/modal-output/log.json` | `19e9ec512061bd36` |
| `modal-python-20250204-162951/modal-output/results.json` | `23a19167b008827b` |
| `modal-python-20250204-162951/modal-output/llm-proxy/experiment-llm-usage.json` | `e9ee688b85072965` |
| `report/report.tex` | `574075af152eed54` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
