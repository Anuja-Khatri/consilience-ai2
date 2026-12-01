# Receipt: `basicconfidencesimulationcopy1-20250204-162824`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-163430`
- Plan record: `data/all-experiments.json#experiment_list[75]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 24 |
| precision | 2 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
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
| C3-N | 5 games (line 16) | reconciles |
| C3-N | 5 games (line 23) | reconciles |
| C3-N | 50 predictions (line 41) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-163430/main.py` | `6d93807b8cfe8c43` |
| `modal-python-20250204-163430/modal-output/stdout.python.txt` | `7396c8934d8bc8e2` |
| `modal-python-20250204-163430/modal-output/log.json` | `691dcf7f4b57c01a` |
| `modal-python-20250204-163430/modal-output/results.json` | `8f3773687469f64b` |
| `modal-python-20250204-163430/modal-output/llm-proxy/experiment-llm-usage.json` | `a3785ed4a9230f92` |
| `report/report.tex` | `f25bbd0d8b4872f0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
