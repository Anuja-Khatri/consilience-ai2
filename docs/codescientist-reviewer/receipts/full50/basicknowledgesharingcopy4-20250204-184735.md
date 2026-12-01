# Receipt: `basicknowledgesharingcopy4-20250204-184735`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-190234`
- Plan record: `data/all-experiments.json#experiment_list[148]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 14 |
| precision | 9 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| basic-knowledge-sharing | idea | located; logs show it invoked |
| Knowledge sharing protocol | build | located; logs show it invoked |
| Task environment | build | not located (no top-level definition shares a name stem) |
| Data storage | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph', 'extract_knowledge']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 46) | reconciles |
| C3-N | 10 episodes (line 108) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-190234/main.py` | `7b9ff4f7fd9e80e4` |
| `modal-python-20250204-190234/modal-output/log.json` | `a097587fc261b31e` |
| `modal-python-20250204-190234/modal-output/results.json` | `ebcfbae4f8df2f87` |
| `report/report.tex` | `fcd523c54f89fe83` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
