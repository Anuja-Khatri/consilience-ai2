# Receipt: `kgstatetrackingcopy2-20250204-195034`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-202711`
- Plan record: `data/all-experiments.json#experiment_list[181]`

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
| `modal-python-20250204-202711/main.py` | `bf82d7eea77dfc7e` |
| `modal-python-20250204-202711/modal-output/stdout.python.txt` | `49a5cc90cb4d798e` |
| `modal-python-20250204-202711/modal-output/log.json` | `cc4b28ac28227c12` |
| `modal-python-20250204-202711/modal-output/results.json` | `4d4325cd0154880a` |
| `modal-python-20250204-202711/modal-output/llm-proxy/experiment-llm-usage.json` | `78dd41bbd82476d9` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
