# Receipt: `templateworldgenerationcopy4-20250204-175511`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-182801`
- Plan record: `data/all-experiments.json#experiment_list[123]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (5)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 80\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 61:

```text
Template-Generated & 80\% (20/25) & 1.48 \\
```

Evidence, `modal-python-20250204-182801/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 169 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 20; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 61:

```text
Template-Generated & 80\% (20/25) & 1.48 \\
```

Evidence, `modal-python-20250204-182801/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 169 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 22; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 72:

```text
1. Direct Success Pattern: In most successful episodes (22/25), the agent completed the task in 1-2 steps by immediately picking up the target object.
```

Evidence, `modal-python-20250204-182801/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 169 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 80\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 86:

```text
The results suggest that template-generated environments can achieve comparable performance to manual environments in terms of enabling successful task completion by the ReAct agent. The slightly lower success rate for template environments
```

Evidence, `modal-python-20250204-182801/modal-output/results.json` :

```text
searched: every numeric leaf, 26 declared recomputations, 169 printed numbers
```

### 5. C2-CB (codescientist-review-1.0)

plan names codeblock 'Non-parametric Bootstrap Resampling'; main.py calls bootstrap_resampling (line 4); results.json, stdout or log.json contains 'p_value' or 'num_resamples' is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[123].codeblock_names_to_use`:

```text
Non-parametric Bootstrap Resampling
```

Evidence, `modal-python-20250204-182801/main.py` line 4:

```text
from experiment_common_library import Logger, llm_response, bootstrap_resampling, generate_difference_scores_dict
```

Evidence, `modal-python-20250204-182801/modal-output` key `bootstrap_output`:

```text
no 'p_value' or 'num_resamples' in results.json, stdout or log.json
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 11 |
| precision | 0 |
| derivable | 7 |
| not found | 4 |
| contradicted | 0 |
| excluded | 12 |

## C2 component usage

| component | kind | status |
|---|---|---|
| Logger/Debugging | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace absent |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| template-world-generation | idea | located; logs show it invoked |
| Environment templates | build | located; logs show it invoked |
| Template-based generator | build | located; logs show it invoked |
| Manual environments | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['TemplateGameGenerator']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 30  (line 16) | reconciles |
| C3-N | 5 environments (line 43) | reconciles |
| C3-N | 5 episodes (line 45) | reconciles |
| C3-N | 5 episodes (line 91) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-182801/main.py` | `be5f50bc80b8851f` |
| `modal-python-20250204-182801/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-182801/modal-output/log.json` | `ff921c1d7134b895` |
| `modal-python-20250204-182801/modal-output/results.json` | `96e5e57aba3eeae5` |
| `modal-python-20250204-182801/modal-output/llm-proxy/experiment-llm-usage.json` | `98983c4dd8977ba1` |
| `report/report.tex` | `db1eb7c04b3ec8cb` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
