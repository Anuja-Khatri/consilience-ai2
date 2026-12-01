# Receipt: `reactivegraphconfidencecopy2-20250204-161957`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-164321`
- Plan record: `data/all-experiments.json#experiment_list[71]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.92; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 56:

```text
\item Mean confidence score: 0.92 (SD=0.15)
```

Evidence, `modal-python-20250204-164321/modal-output/results.json` :

```text
searched: every numeric leaf, 48 declared recomputations, 3020 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 89\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 58:

```text
\item High confidence scores (>0.8) for 89\% of edges
```

Evidence, `modal-python-20250204-164321/modal-output/results.json` :

```text
searched: every numeric leaf, 48 declared recomputations, 3020 printed numbers
```

### 3. C2-ACT (codescientist-review-1.0)

report states a task-performance result; no located code of the tested components (GraphBuildingAgent) is in the data-flow slice of the actions passed to the environment (step calls at main.py lines 266)

Report, `report/report.tex` line 15:

```text
This paper presents a comparative study of two graph-building agents in the TextWorld CookingWorld environment, examining whether confidence-based edge verification improves the accuracy of environment mapping. We implemented and tested a b
```

Evidence, `modal-python-20250204-164321/main.py` line 266:

```text
obs, _, _, info = env.step(action)
```

Evidence, `modal-python-20250204-164321/main.py` line 34:

```text
class GraphBuildingAgent:
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 13 |
| precision | 4 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 4 |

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

Action data flow (C2-ACT): applies; components reaching the action: none

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 15) | reconciles |
| C3-N | 10 episodes (line 32) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-164321/main.py` | `2287b15abbe85c2e` |
| `modal-python-20250204-164321/modal-output/stdout.python.txt` | `aabdc82467cc4305` |
| `modal-python-20250204-164321/modal-output/log.json` | `51d13eeb307171ab` |
| `modal-python-20250204-164321/modal-output/results.json` | `437ff5e6de526364` |
| `modal-python-20250204-164321/modal-output/llm-proxy/experiment-llm-usage.json` | `3a5c6c6a1731032b` |
| `report/report.tex` | `7b517679b638b692` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
