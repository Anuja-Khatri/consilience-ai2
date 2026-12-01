# Receipt: `basicconfidencesimulationcopy4-20250204-163024`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-163713`
- Plan record: `data/all-experiments.json#experiment_list[78]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 15 |
| precision | 2 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 14 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| basic-confidence-simulation | idea | located; logs show it invoked |
| Action sampler | build | not located (no top-level definition shares a name stem) |
| Confidence predictor | build | located; logs show it invoked |
| Random baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ConfidencePredictor']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 games (line 36) | reconciles |
| C3-N | 50 predictions (line 60) | reconciles |
| C3-N | 5 games (line 60) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-163713/main.py` | `e8f831b740291c56` |
| `modal-python-20250204-163713/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-163713/modal-output/log.json` | `7f5e45f4d695b0d8` |
| `modal-python-20250204-163713/modal-output/results.json` | `2f5e780f4f1bb304` |
| `modal-python-20250204-163713/modal-output/llm-proxy/experiment-llm-usage.json` | `cba93ec39780dde3` |
| `report/report.tex` | `c75201d333f1b98e` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
