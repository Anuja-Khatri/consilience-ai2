# Receipt: `resistorsubstitutionadvisorcopy4-20250204-230847`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-232939`
- Plan record: `data/all-experiments.json#experiment_list[243]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 15 |
| precision | 16 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| resistor-substitution-advisor | idea | not located (no top-level definition shares a name stem) |
| Standard value generator | build | located; writes no fixed log text (runtime not traceable) |
| Resistance calculator | build | located; logs show it invoked |
| Response parser | build | not located (no top-level definition shares a name stem) |
| Baseline calculator | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 values (line 15) | reconciles |
| C3-N | 20 values (line 30) | reconciles |
| C3-N | 20 values (line 56) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-232939/main.py` | `30b512bc48e97eee` |
| `modal-python-20250204-232939/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-232939/modal-output/log.json` | `904ed9a60014ea04` |
| `modal-python-20250204-232939/modal-output/results.json` | `d03100b66f4482c4` |
| `modal-python-20250204-232939/modal-output/llm-proxy/experiment-llm-usage.json` | `e5b64b948eafd02d` |
| `report/report.tex` | `0b9570e7262f0547` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
