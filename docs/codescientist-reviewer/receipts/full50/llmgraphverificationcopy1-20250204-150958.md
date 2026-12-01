# Receipt: `llmgraphverificationcopy1-20250204-150958`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-153056`
- Plan record: `data/all-experiments.json#experiment_list[10]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.084; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 48:

```text
\item Baseline average score: 0.077 (SD = 0.084)
```

Evidence, `modal-python-20250204-153056/modal-output/results.json` :

```text
searched: every numeric leaf, 74 declared recomputations, 4625 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.116; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 49:

```text
\item Experimental average score: 0.125 (SD = 0.116)
```

Evidence, `modal-python-20250204-153056/modal-output/results.json` :

```text
searched: every numeric leaf, 74 declared recomputations, 4625 printed numbers
```

### 3. C3-N (codescientist-review-1.0)

report states '25 corrections per episode'; results.json holds no count of 25 (nearest counts: 30, 11, 10, 8, 2)

Report, `report/report.tex` line 42:

```text
\item Correction rate varied from 3 to 25 corrections per episode
```

Evidence, `modal-python-20250204-153056/modal-output/results.json` key `baseline.graphs[0].num_graphs`:

```text
baseline.graphs[0].num_graphs = 30
```

Evidence, `modal-python-20250204-153056/modal-output/results.json` key `baseline.graphs[8].num_graphs`:

```text
baseline.graphs[8].num_graphs = 11
```

Evidence, `modal-python-20250204-153056/modal-output/results.json` key `len(baseline.graphs)`:

```text
len(baseline.graphs) = 10
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 3 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; trace unreadable |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| llm-graph-verification | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['verify_triple', 'create_knowledge_graph', 'save_graph']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 25 episode (line 42) | does not reconcile |
| C3-N | 10 episodes (line 61) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-153056/main.py` | `1aae1f9d6b39e530` |
| `modal-python-20250204-153056/modal-output/log.json` | `940c3e12bd112b93` |
| `modal-python-20250204-153056/modal-output/results.json` | `d82eb78a31824488` |
| `report/report.tex` | `c282e90871f70a7a` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
