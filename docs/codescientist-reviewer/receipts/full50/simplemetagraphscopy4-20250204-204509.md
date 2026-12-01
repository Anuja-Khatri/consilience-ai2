# Receipt: `simplemetagraphscopy4-20250204-204509`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-213654`
- Plan record: `data/all-experiments.json#experiment_list[213]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 1300; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 84:

```text
4. High token usage in all conditions (1300-2000 tokens per episode)
```

Evidence, `modal-python-20250204-213654/modal-output/results.json` :

```text
searched: every numeric leaf, 367 declared recomputations, 2372 printed numbers
```

### 2. C3-N (codescientist-review-1.0)

report states '2000 tokens per episode'; results.json holds no count of 2000 (nearest counts: 9, 8, 7, 6, 5)

Report, `report/report.tex` line 84:

```text
4. High token usage in all conditions (1300-2000 tokens per episode)
```

Evidence, `modal-python-20250204-213654/modal-output/results.json` key `tasks.find-plant.fixed-quick.episodes[1].steps`:

```text
tasks.find-plant.fixed-quick.episodes[1].steps = 9
```

Evidence, `modal-python-20250204-213654/modal-output/results.json` key `tasks.find-living-thing.kg.episodes[1].steps`:

```text
tasks.find-living-thing.kg.episodes[1].steps = 8
```

Evidence, `modal-python-20250204-213654/modal-output/results.json` key `tasks.find-living-thing.kg.episodes[0].steps`:

```text
tasks.find-living-thing.kg.episodes[0].steps = 7
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 42 |
| precision | 2 |
| derivable | 0 |
| not found | 1 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| simple-meta-graphs | idea | located; logs show it invoked |
| Simple graph tracker | build | located; logs show it invoked |
| Mode selector | build | not located (no top-level definition shares a name stem) |
| Performance plotter | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5  (line 16) | reconciles |
| C3-N | 5 episodes (line 40) | reconciles |
| C3-N | 2000 episode (line 84) | does not reconcile |
| C3-N | 5 episodes (line 95) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-213654/main.py` | `e8c4a00a8d3d0935` |
| `modal-python-20250204-213654/modal-output/stdout.python.txt` | `9d30562ac8e4bc51` |
| `modal-python-20250204-213654/modal-output/log.json` | `11dd3bfc904347ff` |
| `modal-python-20250204-213654/modal-output/results.json` | `a72ea6efdf9d33f2` |
| `modal-python-20250204-213654/modal-output/llm-proxy/experiment-llm-usage.json` | `811e9a39626bdbc7` |
| `report/report.tex` | `97311b8b5114889d` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
