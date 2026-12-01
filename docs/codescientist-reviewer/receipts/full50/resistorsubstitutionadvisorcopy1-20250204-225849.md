# Receipt: `resistorsubstitutionadvisorcopy1-20250204-225849`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-231611`
- Plan record: `data/all-experiments.json#experiment_list[240]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-CB (codescientist-review-1.0)

plan names codeblock 'Non-parametric Bootstrap Resampling'; main.py calls bootstrap_resampling (line 10); results.json, stdout or log.json contains 'p_value' or 'num_resamples' is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[240].codeblock_names_to_use`:

```text
Non-parametric Bootstrap Resampling
```

Evidence, `modal-python-20250204-231611/main.py` line 10:

```text
from experiment_common_library import Logger, llm_response, generate_difference_scores_dict, bootstrap_resampling, find_codeblocks
```

Evidence, `modal-python-20250204-231611/modal-output` key `bootstrap_output`:

```text
no 'p_value' or 'num_resamples' in results.json, stdout or log.json
```

## C1 number reconciliation

Not applicable: results.json is not valid JSON: Expecting value: line 1 column 1 (char 0).

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace absent |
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
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-231611/main.py` | `8e3368b81cffb7d5` |
| `modal-python-20250204-231611/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-231611/modal-output/log.json` | `11f2192941047ed2` |
| `modal-python-20250204-231611/modal-output/results.json` | `e3b0c44298fc1c14` |
| `modal-python-20250204-231611/modal-output/llm-proxy/experiment-llm-usage.json` | `9029f825ce5c7623` |
| `report/report.tex` | `58132949d3e9b8e0` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
