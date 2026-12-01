# Receipt: `kgfailuredetectioncopy5-20250204-202209`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **undecidable** (no readable report; no report (report.tex or report PDF))
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-205132`
- Plan record: `data/all-experiments.json#experiment_list[204]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| kg-failure-detection | idea | not located (no top-level definition shares a name stem) |
| KG Builder | build | not located (no top-level definition shares a name stem) |
| KG Feature Extractor | build | not located (no top-level definition shares a name stem) |
| Text Similarity Baseline | build | located; logs show it invoked |
| Keyword Baseline | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-205132/main.py` | `d554f53c1e8f4fc4` |
| `modal-python-20250204-205132/modal-output/stdout.python.txt` | `0a59b7979806113c` |
| `modal-python-20250204-205132/modal-output/log.json` | `3d4f3d053bafd799` |
| `modal-python-20250204-205132/modal-output/results.json` | `ad4dc4babc3dbd8f` |
| `modal-python-20250204-205132/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
