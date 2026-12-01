# Receipt: `simpleplanningagentcopy5-20250204-151924`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152620`
- Plan record: `data/all-experiments.json#experiment_list[49]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 13 |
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
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| simple-planning-agent | idea | located; logs show it invoked |
| Simple Planning Agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['PlanningAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 episodes (line 16) | reconciles |
| C3-N | 20 episodes (line 40) | reconciles |
| C3-N | 20 episodes (line 91) | reconciles |
| C3-B | react (line 16) | executed |
| C3-B | random (line 16) | executed |
| C3-O | raw_results.config.train_seeds / raw_results.config.dev_seeds | not compared (integer seeds index separate folds) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152620/main.py` | `cb86ab42d5135e69` |
| `modal-python-20250204-152620/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152620/modal-output/log.json` | `48901e9d57a7f401` |
| `modal-python-20250204-152620/modal-output/results.json` | `7f10d5cc4126fb29` |
| `modal-python-20250204-152620/modal-output/llm-proxy/experiment-llm-usage.json` | `d5093ea89c67488a` |
| `report/report.tex` | `709c12525619be6b` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
