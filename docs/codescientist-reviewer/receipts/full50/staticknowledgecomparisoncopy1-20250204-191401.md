# Receipt: `staticknowledgecomparisoncopy1-20250204-191401`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-212411`
- Plan record: `data/all-experiments.json#experiment_list[160]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 20 |
| precision | 2 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ConceptNet Knowledge Base | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| static-knowledge-comparison | idea | located; logs show it invoked |
| Knowledge injector | build | located; logs show it invoked |
| Knowledge prompt templates | build | located; logs show it invoked |
| Random baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (code uses eval/exec/globals/setattr/dynamic getattr)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 17) | reconciles |
| C3-N | 10 episodes (line 33) | reconciles |
| C3-N | 10 episodes (line 75) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-212411/main.py` | `cf010ff1196fbc21` |
| `modal-python-20250204-212411/modal-output/stdout.python.txt` | `2d165d1481edc2e8` |
| `modal-python-20250204-212411/modal-output/log.json` | `9b4e3564e1fd0f9e` |
| `modal-python-20250204-212411/modal-output/results.json` | `bc61d93cb15ecf90` |
| `modal-python-20250204-212411/modal-output/llm-proxy/experiment-llm-usage.json` | `7943f0dc6e5064ee` |
| `report/report.tex` | `b5fc83b808406e7f` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
