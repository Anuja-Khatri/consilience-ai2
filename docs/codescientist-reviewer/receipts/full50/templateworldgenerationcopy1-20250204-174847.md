# Receipt: `templateworldgenerationcopy1-20250204-174847`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-191337`
- Plan record: `data/all-experiments.json#experiment_list[120]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 15 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 8 |

## C2 component usage

| component | kind | status |
|---|---|---|
| Logger/Debugging | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| template-world-generation | idea | not located (no top-level definition shares a name stem) |
| Environment templates | build | not located (no top-level definition shares a name stem) |
| Template-based generator | build | not located (no top-level definition shares a name stem) |
| Manual environments | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 environments (line 42) | reconciles |
| C3-N | 5 episodes (line 44) | reconciles |
| C3-N | 7 environments (line 89) | reconciles |
| C3-N | 35 episodes (line 89) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-191337/main.py` | `e58d34cc207f73a2` |
| `modal-python-20250204-191337/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-191337/modal-output/log.json` | `9edef33f93d42602` |
| `modal-python-20250204-191337/modal-output/results.json` | `9821ec0b667e7217` |
| `modal-python-20250204-191337/modal-output/llm-proxy/experiment-llm-usage.json` | `aef8960294cde6ae` |
| `report/report.tex` | `6025b1b767d69039` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
