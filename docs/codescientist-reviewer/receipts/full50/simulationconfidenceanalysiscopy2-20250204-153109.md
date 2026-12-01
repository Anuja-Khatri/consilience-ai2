# Receipt: `simulationconfidenceanalysiscopy2-20250204-153109`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-153617`
- Plan record: `data/all-experiments.json#experiment_list[51]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-ACT (codescientist-review-1.0)

report states a task-performance result; no located code of the tested components (plot_confidence_accuracy) is in the data-flow slice of the actions passed to the environment (step calls at main.py lines 211)

Report, `report/report.tex` line 16:

```text
This paper examines the relationship between large language models' (LLMs) expressed confidence and actual accuracy when predicting state changes in text-based game environments. Using TextWorldExpress's CookingWorld domain, we conducted a 
```

Evidence, `modal-python-20250204-153617/main.py` line 211:

```text
obs, _, _, infos = env.step(action)
```

Evidence, `modal-python-20250204-153617/main.py` line 132:

```text
def plot_confidence_accuracy(episode_data, episode_num):
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 9 |
| precision | 7 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 8 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | not called in code |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simulation-confidence-analysis | idea | located; writes no fixed log text (runtime not traceable) |

Action data flow (C2-ACT): applies; components reaching the action: none

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 7 episodes (line 48) | reconciles |
| C3-N | 9 episodes (line 49) | reconciles |
| C3-N | 20 episodes (line 64) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-153617/main.py` | `080e6350f5630734` |
| `modal-python-20250204-153617/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-153617/modal-output/log.json` | `a4918d52e3e9305c` |
| `modal-python-20250204-153617/modal-output/results.json` | `27ca2b681a140847` |
| `modal-python-20250204-153617/modal-output/llm-proxy/experiment-llm-usage.json` | `b3b4cf73e5e20217` |
| `report/report.tex` | `87081a8fdcd1badb` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
