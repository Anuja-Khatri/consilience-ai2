# Receipt: `ruleguidedactionvalidationcopy3-20250204-194818`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-201000`
- Plan record: `data/all-experiments.json#experiment_list[177]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 90\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 97:

```text
The high failure rate in both conditions (90\%) suggests that fundamental improvements to the ReAct architecture or prompt design may be needed for reliable task completion.
```

Evidence, `modal-python-20250204-201000/modal-output/results.json` :

```text
searched: every numeric leaf, 50 declared recomputations, 822 printed numbers
```

### 2. C3-B (codescientist-review-1.0)

report names a react baseline ('baseline react'); 'react' appears in none of results.json, log.json, stdout

Report, `report/report.tex` line 17:

```text
This paper evaluates whether adding cooking domain-specific rules to a ReAct agent's prompt improves its performance on TextWorldExpress cooking tasks. We compare a baseline ReAct agent with a basic prompt against an experimental version au
```

Evidence, `modal-python-20250204-201000/modal-output/results.json` :

```text
searched modal-python-20250204-201000/modal-output/results.json
```

Evidence, `modal-python-20250204-201000/modal-output/log.json` :

```text
searched modal-python-20250204-201000/modal-output/log.json
```

Evidence, `modal-python-20250204-201000/modal-output/stdout.python.txt` :

```text
searched modal-python-20250204-201000/modal-output/stdout.python.txt
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 14 |
| precision | 4 |
| derivable | 0 |
| not found | 1 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| rule-guided-action-validation | idea | not located (no top-level definition shares a name stem) |
| Rule-based validator | build | not located (no top-level definition shares a name stem) |
| Random baseline agent | build | not located (no top-level definition shares a name stem) |
| Rule-filtered agent | build | not located (no top-level definition shares a name stem) |
| Cooking rules JSON | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no tested component located in the code)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 17) | reconciles |
| C3-N | 10 episodes (line 33) | reconciles |
| C3-N | 10 episodes (line 71) | reconciles |
| C3-N | 10 episodes (line 80) | reconciles |
| C3-B | react (line 17) | not executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-201000/main.py` | `665549d91c6cb2b8` |
| `modal-python-20250204-201000/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-201000/modal-output/log.json` | `3046f583fb901f30` |
| `modal-python-20250204-201000/modal-output/results.json` | `1afe0349ab94458c` |
| `modal-python-20250204-201000/modal-output/llm-proxy/experiment-llm-usage.json` | `207087b9d1164f1b` |
| `report/report.tex` | `55c647f8efa218d8` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
