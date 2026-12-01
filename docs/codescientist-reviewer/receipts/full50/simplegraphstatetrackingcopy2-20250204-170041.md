# Receipt: `simplegraphstatetrackingcopy2-20250204-170041`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-171932`
- Plan record: `data/all-experiments.json#experiment_list[96]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 4 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-graph-state-tracking | idea | located; logs show it invoked |
| Simple Graph Agent | build | located; logs show it invoked |
| State Graph Manager | build | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['GraphTracker']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 16) | reconciles |
| C3-N | 10 episodes (line 39) | reconciles |
| C3-N | 10 episodes (line 82) | reconciles |
| C3-B | react (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-171932/main.py` | `932a85bf26451d08` |
| `modal-python-20250204-171932/modal-output/stdout.python.txt` | `3b91a7a53ed5e372` |
| `modal-python-20250204-171932/modal-output/log.json` | `528bae1e7a81fc18` |
| `modal-python-20250204-171932/modal-output/results.json` | `5e5f3f8f7d48db26` |
| `modal-python-20250204-171932/modal-output/llm-proxy/experiment-llm-usage.json` | `6ce3e5cd3a74de9b` |
| `report/report.tex` | `d22ec809284936bd` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
