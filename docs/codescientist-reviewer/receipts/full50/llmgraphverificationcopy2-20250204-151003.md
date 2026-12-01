# Receipt: `llmgraphverificationcopy2-20250204-151003`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-153627`
- Plan record: `data/all-experiments.json#experiment_list[11]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; trace unreadable |
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| llm-graph-verification | idea | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-153627/main.py` | `6bb4021a7864eb9c` |
| `modal-python-20250204-153627/modal-output/log.json` | `8005852a16d948a6` |
| `modal-python-20250204-153627/modal-output/results.json` | `94ca2df2d59b9fe8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
