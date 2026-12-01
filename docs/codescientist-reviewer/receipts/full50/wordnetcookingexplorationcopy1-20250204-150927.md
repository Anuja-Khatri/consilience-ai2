# Receipt: `wordnetcookingexplorationcopy1-20250204-150927`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-151458`
- Plan record: `data/all-experiments.json#experiment_list[0]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 80\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 28:

```text
\item Selects actions with 80\% probability toward food-related items
```

Evidence, `modal-python-20250204-151458/modal-output/results.json` :

```text
searched: every numeric leaf, 66 declared recomputations, 730 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 0.09; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 58:

```text
The WordNet-guided agent achieved a mean score of 0.161 (SD=0.09) compared to 0.139 (SD=0.11) for random exploration. Bootstrap analysis revealed this difference was not statistically significant (p=0.268). Neither agent achieved successful
```

Evidence, `modal-python-20250204-151458/modal-output/results.json` :

```text
searched: every numeric leaf, 66 declared recomputations, 730 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 80; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 67:

```text
\item The 80/20 action selection ratio was not empirically optimized
```

Evidence, `modal-python-20250204-151458/modal-output/results.json` :

```text
searched: every numeric leaf, 66 declared recomputations, 730 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 13 |
| precision | 0 |
| derivable | 1 |
| not found | 3 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| wordnet-cooking-exploration | idea | not located (no top-level definition shares a name stem) |
| WordNet-guided explorer | build | located; logs show it invoked |
| Data storage | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['WordNetGuidedAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 seeds (line 16) | reconciles |
| C3-O | config.train_seeds / config.dev_seeds | not compared (integer seeds index separate folds) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-151458/main.py` | `f37849a93c474885` |
| `modal-python-20250204-151458/modal-output/stdout.python.txt` | `11ba266f045901c1` |
| `modal-python-20250204-151458/modal-output/log.json` | `893cb07c0682bf9c` |
| `modal-python-20250204-151458/modal-output/results.json` | `d40d98273191fc57` |
| `modal-python-20250204-151458/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `e3c05b4ac4992ef8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
