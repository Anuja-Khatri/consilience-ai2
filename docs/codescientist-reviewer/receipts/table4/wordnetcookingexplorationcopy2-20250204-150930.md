# Receipt: `wordnetcookingexplorationcopy2-20250204-150930`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-152015`
- Plan record: `data/all-experiments.json#experiment_list[1]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 12 |
| precision | 4 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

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
| C3-N | 20  (line 22) | reconciles |
| C3-N | 20 episodes (line 75) | reconciles |
| C3-B | random (line 59) | executed |
| C3-O | config.train_seeds / config.dev_seeds | not compared (integer seeds index separate folds) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152015/main.py` | `27eaaaf3b54ac23c` |
| `modal-python-20250204-152015/modal-output/stdout.python.txt` | `cdaf487e906250de` |
| `modal-python-20250204-152015/modal-output/log.json` | `7cb78848c89642e3` |
| `modal-python-20250204-152015/modal-output/results.json` | `fb448caaf00afa0a` |
| `modal-python-20250204-152015/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `3bab6273b93fda59` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
