# Receipt: `simplemetaphorgraphcopy3-20250204-194014`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194349`
- Plan record: `data/all-experiments.json#experiment_list[172]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 71; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 64:

```text
\item High edge density (71-79\% of possible connections)
```

Evidence, `modal-python-20250204-194349/modal-output/results.json` :

```text
searched: every numeric leaf, 38 declared recomputations, 110 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 71; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 81:

```text
The high proportion of metaphorical relationships identified (71-79\%) suggests that kitchen objects are richly connected through functional and conceptual similarities. This finding supports the implicit hypothesis that meaningful metaphor
```

Evidence, `modal-python-20250204-194349/modal-output/results.json` :

```text
searched: every numeric leaf, 38 declared recomputations, 110 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 18 |
| precision | 5 |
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
| Logger/Debugging | codeblock | called in code; runtime trace present |
| simple-metaphor-graph | idea | located; logs show it invoked |
| Simple Graph Builder | build | not located (no top-level definition shares a name stem) |
| Metaphor Detection Prompt | build | located; logs show it invoked |
| Data Collection Script | build | not located (no top-level definition shares a name stem) |
| Relationship Quality Rating Tool | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194349/main.py` | `5d4bb828b99113fd` |
| `modal-python-20250204-194349/modal-output/stdout.python.txt` | `f764f18345b5d64f` |
| `modal-python-20250204-194349/modal-output/log.json` | `b1879acaf8dd02ad` |
| `modal-python-20250204-194349/modal-output/results.json` | `22d43496fb005bb1` |
| `modal-python-20250204-194349/modal-output/llm-proxy/experiment-llm-usage.json` | `52e5a66fd65733ed` |
| `report/report.tex` | `6afeb89e59930144` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
