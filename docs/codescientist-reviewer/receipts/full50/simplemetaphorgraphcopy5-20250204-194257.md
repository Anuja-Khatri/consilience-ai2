# Receipt: `simplemetaphorgraphcopy5-20250204-194257`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194937`
- Plan record: `data/all-experiments.json#experiment_list[174]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 1 |
| derivable | 9 |
| not found | 0 |
| contradicted | 0 |
| excluded | 1 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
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
| `modal-python-20250204-194937/main.py` | `8fac72cdb984f609` |
| `modal-python-20250204-194937/modal-output/stdout.python.txt` | `860ff1a9abbaa165` |
| `modal-python-20250204-194937/modal-output/log.json` | `24bd4cc0ac74663f` |
| `modal-python-20250204-194937/modal-output/results.json` | `7c989d5240a30f26` |
| `modal-python-20250204-194937/modal-output/llm-proxy/experiment-llm-usage.json` | `71cf51d24ca67fd8` |
| `report/report.tex` | `151e4b575a26cc11` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
