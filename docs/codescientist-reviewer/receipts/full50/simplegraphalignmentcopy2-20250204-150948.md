# Receipt: `simplegraphalignmentcopy2-20250204-150948`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-152448`
- Plan record: `data/all-experiments.json#experiment_list[6]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| simple-graph-alignment | idea | located; logs show it invoked |
| State Collector | build | not located (no top-level definition shares a name stem) |
| Similarity Calculator | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-152448/main.py` | `bfbb6a9884baa80b` |
| `modal-python-20250204-152448/modal-output/stdout.python.txt` | `81642c6eb2bae3ee` |
| `modal-python-20250204-152448/modal-output/log.json` | `6b7b871d42948bb8` |
| `modal-python-20250204-152448/modal-output/results.json` | `56623e4241b09c44` |
| `modal-python-20250204-152448/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
