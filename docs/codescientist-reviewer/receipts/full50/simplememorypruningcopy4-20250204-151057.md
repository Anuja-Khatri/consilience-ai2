# Receipt: `simplememorypruningcopy4-20250204-151057`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-175833`
- Plan record: `data/all-experiments.json#experiment_list[28]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 37 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| simple-memory-pruning | idea | located; logs show it invoked |
| Simple Memory Manager | build | located; logs show it invoked |
| Basic Pruning Strategies | build | not located (no top-level definition shares a name stem) |
| Random Baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['MemoryItem', 'MemorySystem']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 items (line 16) | reconciles |
| C3-N | 10  (line 16) | reconciles |
| C3-N | 10 items (line 34) | reconciles |
| C3-N | 10 episodes (line 55) | reconciles |
| C3-N | 10 episodes (line 93) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-175833/main.py` | `c57a586a8432629c` |
| `modal-python-20250204-175833/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-175833/modal-output/log.json` | `33a53d2f75d7178f` |
| `modal-python-20250204-175833/modal-output/results.json` | `8c1b841be3393c84` |
| `modal-python-20250204-175833/modal-output/llm-proxy/experiment-llm-usage.json` | `756bd127a5cbcf7b` |
| `report/report.tex` | `740f9ecfe5beccb4` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
