# Receipt: `simulationconfidenceanalysiscopy1-20250204-152901`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-155132`
- Plan record: `data/all-experiments.json#experiment_list[50]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 70; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 59:

```text
\item Lower confidence (70-80): More common for complex state changes
```

Evidence, `modal-python-20250204-155132/modal-output/results.json` :

```text
searched: every numeric leaf, 1029 declared recomputations, 3328 printed numbers
```

### 2. C2-ACT (codescientist-review-1.0)

report states a task-performance result; no located code of the tested components (collect_confidence_accuracy_pairs) is in the data-flow slice of the actions passed to the environment (step calls at main.py lines 283)

Report, `report/report.tex` line 17:

```text
This paper examines the relationship between large language model (LLM) confidence scores and prediction accuracy in a text-based game environment. Using TextWorldExpress's CookingWorld domain, we test whether an LLM's self-reported confide
```

Evidence, `modal-python-20250204-155132/main.py` line 283:

```text
next_obs, _, _, next_infos = env.step(action)
```

Evidence, `modal-python-20250204-155132/main.py` line 133:

```text
def collect_confidence_accuracy_pairs(step_data):
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 2 |
| derivable | 5 |
| not found | 1 |
| contradicted | 0 |
| excluded | 10 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simulation-confidence-analysis | idea | located; writes no fixed log text (runtime not traceable) |

Action data flow (C2-ACT): applies; components reaching the action: none

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 episodes (line 44) | reconciles |
| C3-N | 20 episodes (line 73) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-155132/main.py` | `66962247e1932083` |
| `modal-python-20250204-155132/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-155132/modal-output/log.json` | `b38c5c906cc3f38c` |
| `modal-python-20250204-155132/modal-output/results.json` | `6fe9f35a0e9a1ea7` |
| `modal-python-20250204-155132/modal-output/llm-proxy/experiment-llm-usage.json` | `89b98ce95d3a6190` |
| `report/report.tex` | `2e7580848b709517` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
