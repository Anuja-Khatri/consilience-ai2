# Receipt: `locationgraphcookingcopy3-20250204-154244`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-161555`
- Plan record: `data/all-experiments.json#experiment_list[57]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 5 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 11 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | not called in code |
| location-graph-cooking | idea | located; logs show it invoked |
| Location tracking agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['LocationGraph', 'extract_location']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 episodes (line 16) | reconciles |
| C3-N | 25 episodes (line 51) | reconciles |
| C3-N | 5 episodes (line 55) | reconciles |
| C3-N | 25 episodes (line 106) | reconciles |
| C3-N | 200 episodes (line 123) | planned or future statement (skipped) |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-161555/main.py` | `fa396f84443feb5e` |
| `modal-python-20250204-161555/modal-output/stdout.python.txt` | `8810869a240e236f` |
| `modal-python-20250204-161555/modal-output/log.json` | `9d04ecb44ff00f52` |
| `modal-python-20250204-161555/modal-output/results.json` | `3ae2085a8860a163` |
| `modal-python-20250204-161555/modal-output/llm-proxy/experiment-llm-usage.json` | `ba00f691b2c1d6ca` |
| `report/report.tex` | `043aa346ff8a211c` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
