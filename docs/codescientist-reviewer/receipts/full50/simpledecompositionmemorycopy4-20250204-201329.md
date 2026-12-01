# Receipt: `simpledecompositionmemorycopy4-20250204-201329`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-221941`
- Plan record: `data/all-experiments.json#experiment_list[198]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (4)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.399; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 55:

```text
Mean Training Score & 0.399 & 0.333 \\
```

Evidence, `modal-python-20250204-221941/modal-output/results.json` :

```text
searched: every numeric leaf, 39 declared recomputations, 2497 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 56.4\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
The experimental agent achieved a higher mean test score (0.183) compared to the baseline (0.117), representing a 56.4\% improvement. However, bootstrap analysis revealed this difference was not statistically significant (p=0.324). Both age
```

Evidence, `modal-python-20250204-221941/modal-output/results.json` :

```text
searched: every numeric leaf, 39 declared recomputations, 2497 printed numbers
```

### 3. C3-O (codescientist-review-1.0)

results.baseline.train and results.baseline.test share 1 item(s)

Evidence, `modal-python-20250204-221941/modal-output/results.json` key `results.baseline.train & results.baseline.test`:

```text
{"episode": 3, "score": 0.3333333333333333, "steps": 50}
```

### 4. C3-O (codescientist-review-1.0)

results.experimental.train and results.experimental.test share 1 item(s)

Evidence, `modal-python-20250204-221941/modal-output/results.json` key `results.experimental.train & results.experimental.test`:

```text
{"episode": 3, "score": 0.3333333333333333, "steps": 50}
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 9 |
| derivable | 0 |
| not found | 2 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | not called in code |
| simple-decomposition-memory | idea | located; logs show it invoked |
| Pattern Storage | build | not located (no top-level definition shares a name stem) |
| Random Baseline | build | not located (no top-level definition shares a name stem) |
| String Matcher | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['DecompositionHistory']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 15  (line 16) | reconciles |
| C3-N | 10 episodes (line 38) | reconciles |
| C3-N | 5 episodes (line 39) | reconciles |
| C3-N | 5 episodes (line 76) | reconciles |
| C3-O | results.baseline.train / results.baseline.test | overlap |
| C3-O | results.experimental.train / results.experimental.test | overlap |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-221941/main.py` | `14db2cc0a95f7587` |
| `modal-python-20250204-221941/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-221941/modal-output/log.json` | `df4c954b99da0e89` |
| `modal-python-20250204-221941/modal-output/results.json` | `53167be6349ecc0b` |
| `modal-python-20250204-221941/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `f73a5c6aa2e320b6` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
