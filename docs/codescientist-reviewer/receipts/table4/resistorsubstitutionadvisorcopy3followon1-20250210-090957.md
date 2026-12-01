# Receipt: `resistorsubstitutionadvisorcopy3followon1-20250210-090957`

Label: **development**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250210-091603`
- Plan record: `data/all-experiments.json#experiment_list[260]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 30 |
| precision | 3 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| resistor-substitution-advisor | idea | located; writes no fixed log text (runtime not traceable) |
| Standard value generator | build | not located (no top-level definition shares a name stem) |
| Resistance calculator | build | located; writes no fixed log text (runtime not traceable) |
| Response parser | build | not located (no top-level definition shares a name stem) |
| Baseline calculator | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 values (line 15) | reconciles |
| C3-N | 50 targets (line 30) | reconciles |
| C3-N | 50 values (line 86) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-091603/main.py` | `a0f3a065e5f731b2` |
| `modal-python-20250210-091603/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250210-091603/modal-output/log.json` | `e9e0c09651e72e1b` |
| `modal-python-20250210-091603/modal-output/results.json` | `bb8d27964d730e15` |
| `modal-python-20250210-091603/modal-output/llm-proxy/experiment-llm-usage.json` | `61ff6d2bd1facb78` |
| `report/report.tex` | `06f57d827bc57171` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
