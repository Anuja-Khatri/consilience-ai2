# Receipt: `kgstatetrackingcopy4-20250204-195134`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-200550`
- Plan record: `data/all-experiments.json#experiment_list[183]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| kg-state-tracking | idea | located; logs show it invoked |
| Simple KG Constructor | build | not located (no top-level definition shares a name stem) |
| State Predictor | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-200550/main.py` | `31653047cad4c5d6` |
| `modal-python-20250204-200550/modal-output/stdout.python.txt` | `e1e5c6e291b7a19a` |
| `modal-python-20250204-200550/modal-output/log.json` | `21a144cafaaa9efa` |
| `modal-python-20250204-200550/modal-output/results.json` | `9b933e560889e095` |
| `modal-python-20250204-200550/modal-output/llm-proxy/experiment-llm-usage.json` | `6518d5f7caa2d8f0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
