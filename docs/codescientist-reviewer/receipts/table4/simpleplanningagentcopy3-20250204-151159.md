# Receipt: `simpleplanningagentcopy3-20250204-151159`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152918`
- Plan record: `data/all-experiments.json#experiment_list[47]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 9 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| simple-planning-agent | idea | located; logs show it invoked |
| Simple Planning Agent | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (code uses eval/exec/globals/setattr/dynamic getattr)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 episodes (line 23) | reconciles |
| C3-N | 20 episodes (line 51) | reconciles |
| C3-B | react (line 23) | executed |
| C3-B | random (line 23) | executed |
| C3-O | config.train_seeds / config.dev_seeds | not compared (integer seeds index separate folds) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152918/main.py` | `6bd1febf618d0c07` |
| `modal-python-20250204-152918/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152918/modal-output/log.json` | `04398d823b9ddd34` |
| `modal-python-20250204-152918/modal-output/results.json` | `055969253a885850` |
| `modal-python-20250204-152918/modal-output/llm-proxy/experiment-llm-usage.json` | `720aecb9bbaff85b` |
| `report/report.tex` | `95754f319e4ec891` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
