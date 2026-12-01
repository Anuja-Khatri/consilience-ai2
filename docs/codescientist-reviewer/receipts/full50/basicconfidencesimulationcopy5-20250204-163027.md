# Receipt: `basicconfidencesimulationcopy5-20250204-163027`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-164010`
- Plan record: `data/all-experiments.json#experiment_list[79]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.034; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 53:

```text
The small difference between confidence scores for correct vs incorrect predictions (0.034) indicates poor calibration, as the model maintains high confidence even when making incorrect predictions.
```

Evidence, `modal-python-20250204-164010/modal-output/results.json` :

```text
searched: every numeric leaf, 23 declared recomputations, 623 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 3 |
| derivable | 1 |
| not found | 1 |
| contradicted | 0 |
| excluded | 3 |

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
| C3-N | 48 predictions (line 16) | reconciles |
| C3-N | 5 games (line 23) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-164010/main.py` | `bbd10d0747befb67` |
| `modal-python-20250204-164010/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-164010/modal-output/log.json` | `fe2a9febdc2cd24c` |
| `modal-python-20250204-164010/modal-output/results.json` | `0f267a33ec3c838f` |
| `modal-python-20250204-164010/modal-output/llm-proxy/experiment-llm-usage.json` | `b03869c8673e4648` |
| `report/report.tex` | `d94bc2f3e15d3242` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
