# Receipt: `basicconfidencesimulationcopy3-20250204-163019`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-163333`
- Plan record: `data/all-experiments.json#experiment_list[77]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 16 |
| precision | 5 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 1 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| basic-confidence-simulation | idea | not located (no top-level definition shares a name stem) |
| Action sampler | build | located; logs show it invoked |
| Confidence predictor | build | not located (no top-level definition shares a name stem) |
| Random baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['collect_action_data']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-163333/main.py` | `92075c8af59ff3ba` |
| `modal-python-20250204-163333/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-163333/modal-output/log.json` | `b7681eb2b5c2f071` |
| `modal-python-20250204-163333/modal-output/results.json` | `e9091c10afaea873` |
| `modal-python-20250204-163333/modal-output/llm-proxy/experiment-llm-usage.json` | `b58beaf93385f033` |
| `report/report.tex` | `e0ceb44a69556efd` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
