# Receipt: `simplesocialgraphscopy4-20250204-193237`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194451`
- Plan record: `data/all-experiments.json#experiment_list[168]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 11 |
| precision | 5 |
| derivable | 2 |
| not found | 0 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-social-graphs | idea | located; logs show it invoked |
| Simple graph system | build | located; logs show it invoked |
| Basic decision system | build | located; logs show it invoked |
| Evaluation system | build | not located (no top-level definition shares a name stem) |
| Test scenarios | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 24 decisions (line 22) | reconciles |
| C3-N | 5 scenarios (line 37) | reconciles |
| C3-N | 5 decisions (line 37) | reconciles |
| C3-N | 24 decisions (line 87) | reconciles |
| C3-N | 5 scenarios (line 104) | planned or future statement (skipped) |
| C3-N | 20 scenarios (line 104) | planned or future statement (skipped) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194451/main.py` | `95ef4f4e905240f4` |
| `modal-python-20250204-194451/modal-output/stdout.python.txt` | `6318697e1401ff95` |
| `modal-python-20250204-194451/modal-output/log.json` | `d0990a01969aae2d` |
| `modal-python-20250204-194451/modal-output/results.json` | `e41570bee3d3db18` |
| `modal-python-20250204-194451/modal-output/llm-proxy/experiment-llm-usage.json` | `650b38cc81c16b90` |
| `report/report.tex` | `fe45492f9eb7c817` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
