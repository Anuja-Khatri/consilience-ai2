# Receipt: `kgstatetrackingcopy3-20250204-195047`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-200724`
- Plan record: `data/all-experiments.json#experiment_list[182]`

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
| `modal-python-20250204-200724/main.py` | `ffc8ff246ca44334` |
| `modal-python-20250204-200724/modal-output/stdout.python.txt` | `0965bd97c5e437f9` |
| `modal-python-20250204-200724/modal-output/log.json` | `f9ce2c34a011233b` |
| `modal-python-20250204-200724/modal-output/results.json` | `2159d5791f499464` |
| `modal-python-20250204-200724/modal-output/llm-proxy/experiment-llm-usage.json` | `8043a4bf777f2cbb` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
