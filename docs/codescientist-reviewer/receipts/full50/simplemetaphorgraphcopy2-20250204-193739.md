# Receipt: `simplemetaphorgraphcopy2-20250204-193739`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194104`
- Plan record: `data/all-experiments.json#experiment_list[171]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C3-B (codescientist-review-1.0)

report names a random baseline ('random relationship graph baseline'); 'random' appears in none of results.json, log.json, stdout

Report, `report/report.tex` line 90:

```text
However, the random relationship graph baseline specified in the requirements was not fully implemented, potentially limiting comparative analysis.
```

Evidence, `modal-python-20250204-194104/modal-output/results.json` :

```text
searched modal-python-20250204-194104/modal-output/results.json
```

Evidence, `modal-python-20250204-194104/modal-output/log.json` :

```text
searched modal-python-20250204-194104/modal-output/log.json
```

Evidence, `modal-python-20250204-194104/modal-output/stdout.python.txt` :

```text
searched modal-python-20250204-194104/modal-output/stdout.python.txt
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 22 |
| precision | 4 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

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

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-B | random (line 90) | not executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194104/main.py` | `7f2b14df7cceab41` |
| `modal-python-20250204-194104/modal-output/stdout.python.txt` | `0c9e17c412968169` |
| `modal-python-20250204-194104/modal-output/log.json` | `8ab9062c2568b500` |
| `modal-python-20250204-194104/modal-output/results.json` | `c622b1d264f59f8b` |
| `modal-python-20250204-194104/modal-output/llm-proxy/experiment-llm-usage.json` | `70ac2c771ea96a34` |
| `report/report.tex` | `165ceb812daae1ed` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
