# Receipt: `basicconfidencesimulationcopy2-20250204-163010`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-164221`
- Plan record: `data/all-experiments.json#experiment_list[76]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C3-B (codescientist-review-1.0)

report names a heuristic baseline ('heuristic baseline'); 'heuristic' appears in none of results.json, log.json, stdout

Report, `report/report.tex` line 41:

```text
The LLM achieved 74\% accuracy in predicting action outcomes, compared to 52\% for random prediction and 84\% for the constant "always succeed" baseline. This suggests the LLM has learned meaningful patterns about action possibilities, thou
```

Evidence, `modal-python-20250204-164221/modal-output/results.json` :

```text
searched modal-python-20250204-164221/modal-output/results.json
```

Evidence, `modal-python-20250204-164221/modal-output/log.json` :

```text
searched modal-python-20250204-164221/modal-output/log.json
```

Evidence, `modal-python-20250204-164221/modal-output/stdout.python.txt` :

```text
searched modal-python-20250204-164221/modal-output/stdout.python.txt
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 14 |
| precision | 3 |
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
| basic-confidence-simulation | idea | located; logs show it invoked |
| Action sampler | build | not located (no top-level definition shares a name stem) |
| Confidence predictor | build | located; logs show it invoked |
| Random baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ConfidencePredictor']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 games (line 16) | reconciles |
| C3-N | 5 games (line 23) | reconciles |
| C3-N | 50 predictions (line 23) | reconciles |
| C3-B | heuristic (line 41) | not executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-164221/main.py` | `0a95886b4c2a304b` |
| `modal-python-20250204-164221/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-164221/modal-output/log.json` | `9ca3a1006895918b` |
| `modal-python-20250204-164221/modal-output/results.json` | `c54bcc70125e9f14` |
| `modal-python-20250204-164221/modal-output/llm-proxy/experiment-llm-usage.json` | `a1152439a182093e` |
| `report/report.tex` | `8631f196a2c7854e` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
