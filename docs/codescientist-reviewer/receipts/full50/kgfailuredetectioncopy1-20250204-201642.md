# Receipt: `kgfailuredetectioncopy1-20250204-201642`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-221742`
- Plan record: `data/all-experiments.json#experiment_list[200]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-CB (codescientist-review-1.0)

plan names codeblock 'DOT Graphviz Graph'; main.py calls run_dot_graphviz (line 12); to_save/ holds at least one .dot file is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[200].codeblock_names_to_use`:

```text
DOT Graphviz Graph
```

Evidence, `modal-python-20250204-221742/main.py` line 12:

```text
Logger, run_dot_graphviz, bootstrap_resampling,
```

Evidence, `modal-python-20250204-221742/modal-output` key `dot_files`:

```text
to_save/ holds 0 .dot files
```

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace absent |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| kg-failure-detection | idea | located; logs show it invoked |
| KG Builder | build | not located (no top-level definition shares a name stem) |
| KG Feature Extractor | build | not located (no top-level definition shares a name stem) |
| Text Similarity Baseline | build | located; logs show it invoked |
| Keyword Baseline | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (report states no task-performance result)

## C3 setup reconciliation

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-221742/main.py` | `7da3b886b934064e` |
| `modal-python-20250204-221742/modal-output/stdout.python.txt` | `f13a289fe37317e5` |
| `modal-python-20250204-221742/modal-output/log.json` | `d11f33b42928b3b7` |
| `modal-python-20250204-221742/modal-output/results.json` | `b91aa1a686adfb24` |
| `modal-python-20250204-221742/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
