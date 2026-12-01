# Receipt: `simpleplanningagentcopy2-20250204-151156`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152503`
- Plan record: `data/all-experiments.json#experiment_list[46]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 11 |
| derivable | 3 |
| not found | 0 |
| contradicted | 0 |
| excluded | 7 |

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
| C3-N | 20 episodes (line 31) | reconciles |
| C3-N | 20 episodes (line 82) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152503/main.py` | `f086773b01ad18ef` |
| `modal-python-20250204-152503/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-152503/modal-output/log.json` | `d872487d164ea8a0` |
| `modal-python-20250204-152503/modal-output/results.json` | `d4ebf8b78131f975` |
| `modal-python-20250204-152503/modal-output/llm-proxy/experiment-llm-usage.json` | `44ca8c385e894d2b` |
| `report/report.tex` | `d23c8169ffe22205` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
