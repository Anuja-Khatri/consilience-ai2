# Receipt: `reactknowledgeretrievalcopy4-20250204-151027`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-175710`
- Plan record: `data/all-experiments.json#experiment_list[18]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 5 |
| precision | 5 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 8 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ConceptNet Knowledge Base | codeblock | called in code; no runtime trace defined |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| react-knowledge-retrieval | idea | located; logs show it invoked |
| Knowledge-ReAct | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (code uses eval/exec/globals/setattr/dynamic getattr)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20  (line 16) | reconciles |
| C3-N | 20 episodes (line 37) | reconciles |
| C3-N | 20 episodes (line 90) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-175710/main.py` | `fbeb2c08e54905d3` |
| `modal-python-20250204-175710/modal-output/stdout.python.txt` | `6224cef39261a5df` |
| `modal-python-20250204-175710/modal-output/log.json` | `50cd1be956b7c28e` |
| `modal-python-20250204-175710/modal-output/results.json` | `09dc894698e1e7eb` |
| `modal-python-20250204-175710/modal-output/llm-proxy/experiment-llm-usage.json` | `a387dd6b6760fe21` |
| `report/report.tex` | `7bce738625331fd0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
