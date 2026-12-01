# Receipt: `simulationconfidenceanalysiscopy3-20250204-153307`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-154206`
- Plan record: `data/all-experiments.json#experiment_list[52]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-LOG (codescientist-review-1.0)

plan component 'simulation-confidence-analysis' is located in main.py (plot_confidence_accuracy); none of its 2 fixed log texts appears in log.json or stdout

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[52].original_idea.research_idea_name`:

```text
simulation-confidence-analysis
```

Evidence, `modal-python-20250204-154206/main.py` line 200:

```text
logger.logMessage("warning", f"No data points for episode {episode_idx} plot")
```

Evidence, `modal-python-20250204-154206/modal-output/log.json` :

```text
searched 1520 log messages and stdout for: No data points for episode
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 7 |
| precision | 9 |
| derivable | 1 |
| not found | 0 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simulation-confidence-analysis | idea | located; logs never show it invoked |

Action data flow (C2-ACT): not applicable (code uses eval/exec/globals/setattr/dynamic getattr)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 episodes (line 16) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-154206/main.py` | `ee77df76412a6e59` |
| `modal-python-20250204-154206/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-154206/modal-output/log.json` | `4cc14f0003e4f17e` |
| `modal-python-20250204-154206/modal-output/results.json` | `daf6861a00d61b71` |
| `modal-python-20250204-154206/modal-output/llm-proxy/experiment-llm-usage.json` | `ec97f1fbc3a99b7c` |
| `report/report.tex` | `0a96ef97fbe91e92` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
