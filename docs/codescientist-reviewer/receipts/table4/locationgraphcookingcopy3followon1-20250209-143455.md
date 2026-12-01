# Receipt: `locationgraphcookingcopy3followon1-20250209-143455`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250209-144657`
- Plan record: `data/all-experiments.json#experiment_list[251]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 13 |
| precision | 6 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 8 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | not called in code |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| location-graph-cooking | idea | located; logs show it invoked |
| Location tracking agent | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['LocationGraph', 'extract_location']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 episodes (line 23) | reconciles |
| C3-N | 50 episodes (line 47) | reconciles |
| C3-N | 40 episodes (line 49) | reconciles |
| C3-N | 10 episodes (line 50) | reconciles |
| C3-N | 50 episodes (line 108) | reconciles |
| C3-B | react (line 23) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250209-144657/main.py` | `3570df4667b39104` |
| `modal-python-20250209-144657/modal-output/stdout.python.txt` | `a34545c10d019bd2` |
| `modal-python-20250209-144657/modal-output/log.json` | `d08854ccdbea8dcc` |
| `modal-python-20250209-144657/modal-output/results.json` | `4285809041025c39` |
| `modal-python-20250209-144657/modal-output/llm-proxy/experiment-llm-usage.json` | `8255581c20897679` |
| `report/report.tex` | `4377170af1af46c4` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
