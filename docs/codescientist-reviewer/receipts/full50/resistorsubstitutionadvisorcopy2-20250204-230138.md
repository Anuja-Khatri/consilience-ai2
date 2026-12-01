# Receipt: `resistorsubstitutionadvisorcopy2-20250204-230138`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-232227`
- Plan record: `data/all-experiments.json#experiment_list[241]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 19 |
| precision | 13 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| resistor-substitution-advisor | idea | located; writes no fixed log text (runtime not traceable) |
| Standard value generator | build | located; writes no fixed log text (runtime not traceable) |
| Resistance calculator | build | located; logs show it invoked |
| Response parser | build | not located (no top-level definition shares a name stem) |
| Baseline calculator | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 values (line 82) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-232227/main.py` | `fc3c5296e988cb0e` |
| `modal-python-20250204-232227/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-232227/modal-output/log.json` | `d78e531a848db663` |
| `modal-python-20250204-232227/modal-output/results.json` | `a04670cddf9439c3` |
| `modal-python-20250204-232227/modal-output/llm-proxy/experiment-llm-usage.json` | `349b2c10f5a5040c` |
| `report/report.tex` | `ba1076866a002745` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
