# Receipt: `twostagegamegenerationcopy1-20250204-155033`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-203330`
- Plan record: `data/all-experiments.json#experiment_list[60]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 15 |
| precision | 4 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| two-stage-game-generation | idea | not located (no top-level definition shares a name stem) |
| Simple game template | build | not located (no top-level definition shares a name stem) |
| Game executor | build | not located (no top-level definition shares a name stem) |
| Mechanics checker | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 games (line 42) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-203330/main.py` | `5b144f60be81e4b6` |
| `modal-python-20250204-203330/modal-output/stdout.python.txt` | `3479e0aa71fd6ad3` |
| `modal-python-20250204-203330/modal-output/log.json` | `8d88f51ec338e8bb` |
| `modal-python-20250204-203330/modal-output/results.json` | `9af88a6f45195a08` |
| `modal-python-20250204-203330/modal-output/llm-proxy/experiment-llm-usage.json` | `8b76d4662cd70c41` |
| `report/report.tex` | `c0960e2ea73beae2` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
