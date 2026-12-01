# Receipt: `hierarchicaleliminationcopy4-20250204-151131`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-154950`
- Plan record: `data/all-experiments.json#experiment_list[38]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (3)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 18.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 57:

```text
\item Hierarchical: 18.2 seconds per episode
```

Evidence, `modal-python-20250204-154950/modal-output/results.json` :

```text
searched: every numeric leaf, 92 declared recomputations, 9135 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 19.4; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 58:

```text
\item Flat: 19.4 seconds per episode
```

Evidence, `modal-python-20250204-154950/modal-output/results.json` :

```text
searched: every numeric leaf, 92 declared recomputations, 9135 printed numbers
```

### 3. C2-CB (codescientist-review-1.0)

plan names codeblock 'Non-parametric Bootstrap Resampling'; main.py calls bootstrap_resampling (line 8); results.json, stdout or log.json contains 'p_value' or 'num_resamples' is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[38].codeblock_names_to_use`:

```text
Non-parametric Bootstrap Resampling
```

Evidence, `modal-python-20250204-154950/main.py` line 8:

```text
from experiment_common_library import Logger, llm_response, bootstrap_resampling, generate_difference_scores_dict
```

Evidence, `modal-python-20250204-154950/modal-output` key `bootstrap_output`:

```text
no 'p_value' or 'num_resamples' in results.json, stdout or log.json
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 0 |
| derivable | 3 |
| not found | 2 |
| contradicted | 0 |
| excluded | 10 |

## C2 component usage

| component | kind | status |
|---|---|---|
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace absent |
| hierarchical-elimination | idea | not located (no top-level definition shares a name stem) |
| Hierarchical Eliminator | build | not located (no top-level definition shares a name stem) |
| Memory Profiler | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 34) | reconciles |
| C3-N | 10 episodes (line 66) | reconciles |
| C3-N | 50 episodes (line 79) | planned or future statement (skipped) |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-154950/main.py` | `20831e999b624449` |
| `modal-python-20250204-154950/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-154950/modal-output/log.json` | `9ae109a21a2f3163` |
| `modal-python-20250204-154950/modal-output/results.json` | `be079b3cda7dd4c9` |
| `modal-python-20250204-154950/modal-output/llm-proxy/experiment-llm-usage.json` | `4e6932e7d64be22d` |
| `report/report.tex` | `f409e9bc86d912e6` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
