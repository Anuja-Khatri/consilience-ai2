# Receipt: `cookinggraphexplorercopy2-20250204-163700`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-164658`
- Plan record: `data/all-experiments.json#experiment_list[81]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (4)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.134; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 55:

```text
The container knowledge agent achieved a mean score of 0.222 (SD = 0.134) compared to the random agent's mean score of 0.202 (SD = 0.147). Bootstrap resampling analysis with 10,000 samples yielded a p-value of 0.340, indicating the performa
```

Evidence, `modal-python-20250204-164658/modal-output/results.json` :

```text
searched: every numeric leaf, 52 declared recomputations, 1565 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.147; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 55:

```text
The container knowledge agent achieved a mean score of 0.222 (SD = 0.134) compared to the random agent's mean score of 0.202 (SD = 0.147). Bootstrap resampling analysis with 10,000 samples yielded a p-value of 0.340, indicating the performa
```

Evidence, `modal-python-20250204-164658/modal-output/results.json` :

```text
searched: every numeric leaf, 52 declared recomputations, 1565 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 0.134; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 65:

```text
Container Knowledge & 0.222 & 0.134 \\
```

Evidence, `modal-python-20250204-164658/modal-output/results.json` :

```text
searched: every numeric leaf, 52 declared recomputations, 1565 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 0.147; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 66:

```text
Random Baseline & 0.202 & 0.147 \\
```

Evidence, `modal-python-20250204-164658/modal-output/results.json` :

```text
searched: every numeric leaf, 52 declared recomputations, 1565 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 7 |
| precision | 8 |
| derivable | 0 |
| not found | 4 |
| contradicted | 0 |
| excluded | 2 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| cooking-graph-explorer | idea | not located (no top-level definition shares a name stem) |
| Container Knowledge Agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['ContainerKnowledgeAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 80) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-164658/main.py` | `7502c8ba3aac2018` |
| `modal-python-20250204-164658/modal-output/stdout.python.txt` | `39a3ae58b9dbcc29` |
| `modal-python-20250204-164658/modal-output/log.json` | `e1cfb5ca78a005a1` |
| `modal-python-20250204-164658/modal-output/results.json` | `06c422d689e51140` |
| `modal-python-20250204-164658/modal-output/llm-proxy/experiment-llm-usage.json` | `73dab968f2b41004` |
| `report/report.tex` | `e06f5ad8367813c6` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
