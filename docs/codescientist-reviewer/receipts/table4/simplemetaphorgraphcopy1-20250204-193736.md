# Receipt: `simplemetaphorgraphcopy1-20250204-193736`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194449`
- Plan record: `data/all-experiments.json#experiment_list[170]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 69; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 86:

```text
\item Metaphorical relationships are abundant, with 69-76\% as many metaphorical connections as spatial co-occurrences
```

Evidence, `modal-python-20250204-194449/modal-output/results.json` :

```text
searched: every numeric leaf, 71 declared recomputations, 199 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 15 |
| precision | 4 |
| derivable | 0 |
| not found | 1 |
| contradicted | 0 |
| excluded | 2 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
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
| `modal-python-20250204-194449/main.py` | `2c755a0917eaf661` |
| `modal-python-20250204-194449/modal-output/stdout.python.txt` | `9a7630a5c554d5cc` |
| `modal-python-20250204-194449/modal-output/log.json` | `f64499e746c988f6` |
| `modal-python-20250204-194449/modal-output/results.json` | `c8a388a08a026a3e` |
| `modal-python-20250204-194449/modal-output/llm-proxy/experiment-llm-usage.json` | `66c50757b182a069` |
| `report/report.tex` | `d114223364f5af6d` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
