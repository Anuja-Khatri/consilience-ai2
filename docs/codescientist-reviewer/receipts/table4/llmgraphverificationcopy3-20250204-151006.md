# Receipt: `llmgraphverificationcopy3-20250204-151006`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-153813`
- Plan record: `data/all-experiments.json#experiment_list[12]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 32.5; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 69:

```text
Nodes & 40.2 & 32.5 \\
```

Evidence, `modal-python-20250204-153813/modal-output/results.json` :

```text
searched: every numeric leaf, 69 declared recomputations, 894 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.042; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 71:

```text
Density & 0.034 & 0.042 \\
```

Evidence, `modal-python-20250204-153813/modal-output/results.json` :

```text
searched: every numeric leaf, 69 declared recomputations, 894 printed numbers
```

### 3. C2-ACT (codescientist-review-1.0)

report states a task-performance result; no located code of the tested components (VerificationStats, KnowledgeGraph, verify_triple) is in the data-flow slice of the actions passed to the environment (step calls at main.py lines 226, 257)

Report, `report/report.tex` line 22:

```text
This paper evaluates whether Large Language Model (LLM) verification can improve the accuracy of automatically extracted knowledge graphs in text-based game environments. Using a controlled experiment in the CookingWorld domain, we compare 
```

Evidence, `modal-python-20250204-153813/main.py` line 226:

```text
obs, _, _, info = env.step(action)
```

Evidence, `modal-python-20250204-153813/main.py` line 42:

```text
class VerificationStats:
```

Evidence, `modal-python-20250204-153813/main.py` line 69:

```text
class KnowledgeGraph:
```

Evidence, `modal-python-20250204-153813/main.py` line 164:

```text
def verify_triple(state_desc: str, triple: Tuple[str, str, Union[str, List]], stats: VerificationStats) -> bool:
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 7 |
| derivable | 3 |
| not found | 2 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| llm-graph-verification | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: none

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 22) | reconciles |
| C3-N | 10 episodes (line 97) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-153813/main.py` | `e8dd418b39478733` |
| `modal-python-20250204-153813/modal-output/stdout.python.txt` | `fce30b2598f9c6da` |
| `modal-python-20250204-153813/modal-output/log.json` | `2a0e3c192eddc569` |
| `modal-python-20250204-153813/modal-output/results.json` | `5342ff3094fffea7` |
| `modal-python-20250204-153813/modal-output/llm-proxy/experiment-llm-usage.json` | `693625f96d2876ff` |
| `report/report.tex` | `1100454f9f0dc5c0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
