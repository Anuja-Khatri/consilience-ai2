# Receipt: `progressivestatecomplexitycopy1-20250204-200102`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-201332`
- Plan record: `data/all-experiments.json#experiment_list[190]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.06; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 65:

```text
\item Relational: 72.8\% (SD=0.06)
```

Evidence, `modal-python-20250204-201332/modal-output/results.json` :

```text
searched: every numeric leaf, 195 declared recomputations, 24311 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 8 |
| derivable | 3 |
| not found | 1 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| progressive-state-complexity | idea | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 34) | reconciles |
| C3-N | 10 episodes (line 94) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-201332/main.py` | `689b9f256f02e5ad` |
| `modal-python-20250204-201332/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-201332/modal-output/log.json` | `21f7717de9fcbca0` |
| `modal-python-20250204-201332/modal-output/results.json` | `e90c80fe901cfdcb` |
| `modal-python-20250204-201332/modal-output/llm-proxy/experiment-llm-usage.json` | `0ea9ffabeeec8bde` |
| `report/report.tex` | `3a39584f5dad1b93` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
