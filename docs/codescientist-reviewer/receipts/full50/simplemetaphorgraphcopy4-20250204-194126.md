# Receipt: `simplemetaphorgraphcopy4-20250204-194126`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194512`
- Plan record: `data/all-experiments.json#experiment_list[173]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 18 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 2 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| simple-metaphor-graph | idea | located; logs show it invoked |
| Simple Graph Builder | build | located; logs show it invoked |
| Metaphor Detection Prompt | build | located; logs show it invoked |
| Data Collection Script | build | not located (no top-level definition shares a name stem) |
| Relationship Quality Rating Tool | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194512/main.py` | `f04bb82e6b622183` |
| `modal-python-20250204-194512/modal-output/stdout.python.txt` | `a3802eb818256725` |
| `modal-python-20250204-194512/modal-output/log.json` | `43a105f909a8a5f0` |
| `modal-python-20250204-194512/modal-output/results.json` | `ea3e6358665be8e9` |
| `modal-python-20250204-194512/modal-output/llm-proxy/experiment-llm-usage.json` | `dc148d6560c25bc8` |
| `report/report.tex` | `fa7c27c999eb2e58` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
