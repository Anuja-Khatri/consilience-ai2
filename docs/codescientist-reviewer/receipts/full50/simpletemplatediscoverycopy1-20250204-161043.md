# Receipt: `simpletemplatediscoverycopy1-20250204-161043`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-163145`
- Plan record: `data/all-experiments.json#experiment_list[65]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 14 |
| precision | 7 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 9 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-template-discovery | idea | located; logs show it invoked |
| Template discovery module | build | located; logs show it invoked |
| Modified random agent | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['TemplateDiscoveryExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25  (line 16) | reconciles |
| C3-N | 25 episodes (line 52) | reconciles |
| C3-N | 25 episodes (line 100) | reconciles |
| C3-N | 100 episodes (line 109) | planned or future statement (skipped) |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-163145/main.py` | `cb12795a7fa99607` |
| `modal-python-20250204-163145/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-163145/modal-output/log.json` | `12eb42146be20344` |
| `modal-python-20250204-163145/modal-output/results.json` | `d44ee142144c4fc8` |
| `modal-python-20250204-163145/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `af95d4f695c77e5e` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
