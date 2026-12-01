# Receipt: `resistorsubstitutionadvisorcopy3-20250204-230453`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-234747`
- Plan record: `data/all-experiments.json#experiment_list[242]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 19 |
| precision | 3 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| resistor-substitution-advisor | idea | located; writes no fixed log text (runtime not traceable) |
| Standard value generator | build | not located (no top-level definition shares a name stem) |
| Resistance calculator | build | located; writes no fixed log text (runtime not traceable) |
| Response parser | build | not located (no top-level definition shares a name stem) |
| Baseline calculator | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 values (line 14) | reconciles |
| C3-N | 20 values (line 29) | reconciles |
| C3-N | 20 values (line 73) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-234747/main.py` | `4e6b9da2057d3117` |
| `modal-python-20250204-234747/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-234747/modal-output/log.json` | `8e3929693100831a` |
| `modal-python-20250204-234747/modal-output/results.json` | `e8e7554ba7bad3e1` |
| `modal-python-20250204-234747/modal-output/llm-proxy/experiment-llm-usage.json` | `49fd2bb112fadabb` |
| `report/report.tex` | `6e8d5306822cc6a8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
