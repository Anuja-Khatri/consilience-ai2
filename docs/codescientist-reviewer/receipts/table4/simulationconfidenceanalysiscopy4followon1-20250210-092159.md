# Receipt: `simulationconfidenceanalysiscopy4followon1-20250210-092159`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report-watermarked/report.tex` (tex)
- Final run: `modal-python-20250210-093337`
- Plan record: `data/all-experiments.json#experiment_list[266]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (5)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.16; no results value, printed number or declared recomputation agrees with it

Report, `report-watermarked/report.tex` line 22:

```text
This paper examines the relationship between large language model (LLM) confidence scores and prediction accuracy in a text-based game environment. We conducted a pilot study using TextWorldExpress's CookingWorld to test whether LLM self-re
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` :

```text
searched: every numeric leaf, 2454 declared recomputations, 7692 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.16; no results value, printed number or declared recomputation agrees with it

Report, `report-watermarked/report.tex` line 72:

```text
\item Weak overall correlation (mean $r = 0.16$ across episodes)
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` :

```text
searched: every numeric leaf, 2454 declared recomputations, 7692 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states -0.04; no results value, printed number or declared recomputation agrees with it

Report, `report-watermarked/report.tex` line 73:

```text
\item High variance in correlation between episodes (range: -0.04 to 0.57)
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` :

```text
searched: every numeric leaf, 2454 declared recomputations, 7692 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 0.54; no results value, printed number or declared recomputation agrees with it

Report, `report-watermarked/report.tex` line 74:

```text
\item ROC analysis shows confidence scores perform only slightly better than random at predicting accuracy (AUC = 0.54)
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` :

```text
searched: every numeric leaf, 2454 declared recomputations, 7692 printed numbers
```

### 5. C3-N (codescientist-review-1.0)

report states '642 state predictions'; results.json holds no count of 642 (nearest counts: 178, 161, 149, 148, 143)

Report, `report-watermarked/report.tex` line 47:

```text
The experiment collected 642 state predictions across 50 episodes, with each prediction including:
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` key `sum(len(episode_data[25].steps[*].accuracy_scores))`:

```text
sum(len(episode_data[25].steps[*].accuracy_scores)) = 178
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` key `sum(len(episode_data[2].steps[*].accuracy_scores))`:

```text
sum(len(episode_data[2].steps[*].accuracy_scores)) = 161
```

Evidence, `modal-python-20250210-093337/modal-output/results.json` key `sum(len(episode_data[46].steps[*].accuracy_scores))`:

```text
sum(len(episode_data[46].steps[*].accuracy_scores)) = 149
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 6 |
| precision | 1 |
| derivable | 0 |
| not found | 4 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| simulation-confidence-analysis | idea | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 episodes (line 22) | reconciles |
| C3-N | 600 predictions (line 22) | bounded (skipped) |
| C3-N | 50 episodes (line 33) | reconciles |
| C3-N | 642 predictions (line 47) | does not reconcile |
| C3-N | 50 episodes (line 47) | reconciles |
| C3-N | 50 episodes (line 94) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-093337/main.py` | `70b4632c7947537e` |
| `modal-python-20250210-093337/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250210-093337/modal-output/log.json` | `50010f358fbef366` |
| `modal-python-20250210-093337/modal-output/results.json` | `d3fa63e4060fae54` |
| `modal-python-20250210-093337/modal-output/llm-proxy/experiment-llm-usage.json` | `2e574764fd02d34f` |
| `report-watermarked/report.tex` | `65b0892a92af8555` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
