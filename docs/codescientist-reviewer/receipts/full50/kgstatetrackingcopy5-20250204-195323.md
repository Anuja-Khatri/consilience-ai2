# Receipt: `kgstatetrackingcopy5-20250204-195323`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `None` (None)
- Final run: `modal-python-20250204-200547`
- Plan record: `data/all-experiments.json#experiment_list[184]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-CB (codescientist-review-1.0)

plan names codeblock 'DOT Graphviz Graph'; main.py calls run_dot_graphviz (line 8); to_save/ holds at least one .dot file is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[184].codeblock_names_to_use`:

```text
DOT Graphviz Graph
```

Evidence, `modal-python-20250204-200547/main.py` line 8:

```text
from experiment_common_library import Logger, llm_response, run_dot_graphviz
```

Evidence, `modal-python-20250204-200547/modal-output` key `dot_files`:

```text
to_save/ holds 0 .dot files
```

## C1 number reconciliation

Not applicable: no report.

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace absent |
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
| `modal-python-20250204-200547/main.py` | `2ababeec74c37b32` |
| `modal-python-20250204-200547/modal-output/stdout.python.txt` | `3743a00faaa264f2` |
| `modal-python-20250204-200547/modal-output/log.json` | `8b7629e75a832438` |
| `modal-python-20250204-200547/modal-output/results.json` | `c2e4c7ee43ee72c7` |
| `modal-python-20250204-200547/modal-output/llm-proxy/experiment-llm-usage.json` | `b208a7323c822113` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
