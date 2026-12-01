# Receipt: `cookinggraphexplorercopy3-20250204-163713`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-165231`
- Plan record: `data/all-experiments.json#experiment_list[82]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.196; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 50:

```text
\item Container-Augmented ReAct mean score: 0.275 (SD = 0.196)
```

Evidence, `modal-python-20250204-165231/modal-output/results.json` :

```text
searched: every numeric leaf, 19 declared recomputations, 246 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.087; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 51:

```text
\item Random Agent mean score: 0.189 (SD = 0.087)
```

Evidence, `modal-python-20250204-165231/modal-output/results.json` :

```text
searched: every numeric leaf, 19 declared recomputations, 246 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 2 |
| precision | 6 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| cooking-graph-explorer | idea | located; logs show it invoked |
| Container Knowledge Agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['ContainerKnowledgeGraph', 'extract_container_relationships', 'ContainerReActAgent', 'run_container_react_agent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 26) | reconciles |
| C3-N | 25 episodes (line 58) | reconciles |
| C3-B | random (line 16) | executed |
| C3-B | react (line 86) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-165231/main.py` | `da75b99141e28633` |
| `modal-python-20250204-165231/modal-output/stdout.python.txt` | `860ff1a9abbaa165` |
| `modal-python-20250204-165231/modal-output/log.json` | `8a6f6a83bf7ac260` |
| `modal-python-20250204-165231/modal-output/results.json` | `dbcb339ef1434712` |
| `modal-python-20250204-165231/modal-output/llm-proxy/experiment-llm-usage.json` | `1d328d8ec6d97251` |
| `report/report.tex` | `4ab15d23b045e76b` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
