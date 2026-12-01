# Receipt: `kgstatetrackingcopy1-20250204-194947`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-203010`
- Plan record: `data/all-experiments.json#experiment_list[180]`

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
| kg-state-tracking | idea | located; writes no fixed log text (runtime not traceable) |
| Simple KG Constructor | build | not located (no top-level definition shares a name stem) |
| State Predictor | build | located; writes no fixed log text (runtime not traceable) |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-203010/main.py` | `52b1b3981517dc38` |
| `modal-python-20250204-203010/modal-output/stdout.python.txt` | `1895e4bfec14219f` |
| `modal-python-20250204-203010/modal-output/log.json` | `f0fb8bd34f001c98` |
| `modal-python-20250204-203010/modal-output/results.json` | `15aa0e31c6118c4e` |
| `modal-python-20250204-203010/modal-output/llm-proxy/experiment-llm-usage.json` | `f073e5ac9f307bc8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
