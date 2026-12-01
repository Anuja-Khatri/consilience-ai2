# Receipt: `subgoalqualityevaluationcopy3-20250204-181919`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194245`
- Plan record: `data/all-experiments.json#experiment_list[132]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 1 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| subgoal-quality-evaluation | idea | not located (no top-level definition shares a name stem) |
| Simple Hierarchical Agent | build | not located (no top-level definition shares a name stem) |
| Subgoal Evaluator | build | not located (no top-level definition shares a name stem) |
| Metrics Calculator | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25  (line 15) | reconciles |
| C3-N | 25 episodes (line 29) | reconciles |
| C3-N | 25 episodes (line 57) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194245/main.py` | `e3d792d6ec32dfe3` |
| `modal-python-20250204-194245/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-194245/modal-output/log.json` | `5df23f719b10ea0f` |
| `modal-python-20250204-194245/modal-output/results.json` | `0ab407c62188bc09` |
| `modal-python-20250204-194245/modal-output/llm-proxy/experiment-llm-usage.json` | `cbdca805e8d5f36f` |
| `report/report.tex` | `4756d17f27125175` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
