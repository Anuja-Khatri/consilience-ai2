# Receipt: `llmgraphverificationcopy5-20250204-151011`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-155846`
- Plan record: `data/all-experiments.json#experiment_list[14]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 7 |
| derivable | 2 |
| not found | 0 |
| contradicted | 0 |
| excluded | 4 |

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

Action data flow (C2-ACT): applies; components reaching the action: ['verify_triple', 'save_graph_as_dot', 'calculate_graph_metrics']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 16) | reconciles |
| C3-N | 10 episodes (line 34) | reconciles |
| C3-N | 10 episodes (line 78) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-155846/main.py` | `9168a5b426e7d0dc` |
| `modal-python-20250204-155846/modal-output/log.json` | `5c3da1ac262a3015` |
| `modal-python-20250204-155846/modal-output/results.json` | `db4193b4f2ed0cb9` |
| `report/report.tex` | `6ee62c9902f154fe` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
