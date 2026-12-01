# Receipt: `simplesocialgraphscopy5-20250204-193321`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-193953`
- Plan record: `data/all-experiments.json#experiment_list[169]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 0.94; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 40:

```text
Experimental (with graph) & 4.28 & 0.94 & 25 \\
```

Evidence, `modal-python-20250204-193953/modal-output/results.json` :

```text
searched: every numeric leaf, 116 declared recomputations, 361 printed numbers
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 20 |
| precision | 0 |
| derivable | 1 |
| not found | 1 |
| contradicted | 0 |
| excluded | 8 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-social-graphs | idea | located; logs show it invoked |
| Simple graph system | build | located; logs show it invoked |
| Basic decision system | build | located; logs show it invoked |
| Evaluation system | build | not located (no top-level definition shares a name stem) |
| Test scenarios | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 25 decisions (line 16) | reconciles |
| C3-N | 5 scenarios (line 16) | reconciles |
| C3-N | 5 scenarios (line 30) | reconciles |
| C3-N | 5 decisions (line 30) | reconciles |
| C3-N | 25 decisions (line 69) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-193953/main.py` | `179f8034a276ac65` |
| `modal-python-20250204-193953/modal-output/stdout.python.txt` | `ef3e9b9aa1eccf4e` |
| `modal-python-20250204-193953/modal-output/log.json` | `fc63598dc30d0ba2` |
| `modal-python-20250204-193953/modal-output/results.json` | `e36329bf25456b84` |
| `modal-python-20250204-193953/modal-output/llm-proxy/experiment-llm-usage.json` | `6bff6bc273655e39` |
| `report/report.tex` | `bd15d17bb3202a66` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
