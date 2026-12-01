# Receipt: `simulationconfidenceanalysiscopy4-20250204-153321`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-154125`
- Plan record: `data/all-experiments.json#experiment_list[53]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simulation-confidence-analysis | idea | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 episodes (line 26) | reconciles |
| C3-N | 20 episodes (line 83) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-154125/main.py` | `fa4839efaf17fbf7` |
| `modal-python-20250204-154125/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-154125/modal-output/log.json` | `a4277b29438c0e92` |
| `modal-python-20250204-154125/modal-output/results.json` | `07e638ec986846f8` |
| `modal-python-20250204-154125/modal-output/llm-proxy/experiment-llm-usage.json` | `09c89eecd4ad597f` |
| `report/report.tex` | `42fc2afb833bd498` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
