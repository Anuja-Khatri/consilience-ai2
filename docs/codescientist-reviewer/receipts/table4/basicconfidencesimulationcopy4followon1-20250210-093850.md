# Receipt: `basicconfidencesimulationcopy4followon1-20250210-093850`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250210-094219`
- Plan record: `data/all-experiments.json#experiment_list[278]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 15.8\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 41:

```text
The LLM achieved an overall accuracy of 65.7\% across 496 predictions, significantly above the 50\% random baseline (p < 0.001 via bootstrap resampling with 10,000 iterations). Individual game accuracies varied substantially, ranging from 2
```

Evidence, `modal-python-20250210-094219/modal-output/results.json` :

```text
searched: every numeric leaf, 20 declared recomputations, 6448 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 16 |
| precision | 0 |
| derivable | 0 |
| not found | 1 |
| contradicted | 0 |
| excluded | 12 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| basic-confidence-simulation | idea | located; logs show it invoked |
| Action sampler | build | not located (no top-level definition shares a name stem) |
| Confidence predictor | build | located; logs show it invoked |
| Random baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ConfidencePredictor']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 games (line 16) | reconciles |
| C3-N | 496 predictions (line 16) | reconciles |
| C3-N | 50 games (line 28) | reconciles |
| C3-N | 496 predictions (line 28) | reconciles |
| C3-N | 496 predictions (line 41) | reconciles |
| C3-N | 50 games (line 89) | reconciles |
| C3-N | 5 games (line 89) | reconciles |
| C3-B | random (line 41) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-094219/main.py` | `2ebe954eda76bcd4` |
| `modal-python-20250210-094219/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250210-094219/modal-output/log.json` | `f18504d1be06a0d0` |
| `modal-python-20250210-094219/modal-output/results.json` | `75f649402cc06e0d` |
| `modal-python-20250210-094219/modal-output/llm-proxy/experiment-llm-usage.json` | `bf1d2e5a0c212353` |
| `report/report.tex` | `364b77df9b5d35ec` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
