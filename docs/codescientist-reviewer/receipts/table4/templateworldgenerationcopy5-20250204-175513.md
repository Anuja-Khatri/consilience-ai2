# Receipt: `templateworldgenerationcopy5-20250204-175513`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-183452`
- Plan record: `data/all-experiments.json#experiment_list[124]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 8 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| Logger/Debugging | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| template-world-generation | idea | located; logs show it invoked |
| Environment templates | build | located; logs show it invoked |
| Template-based generator | build | located; logs show it invoked |
| Manual environments | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['TemplateEnvironmentGenerator']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 environments (line 33) | reconciles |
| C3-N | 5 episodes (line 36) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-183452/main.py` | `15e0d28601e17d0f` |
| `modal-python-20250204-183452/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-183452/modal-output/log.json` | `d0ba705fe7a0f670` |
| `modal-python-20250204-183452/modal-output/results.json` | `ed58496ae9cceadb` |
| `modal-python-20250204-183452/modal-output/llm-proxy/experiment-llm-usage.json` | `6882dad30b7aac53` |
| `report/report.tex` | `2a34e40e7c5fa4e3` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
