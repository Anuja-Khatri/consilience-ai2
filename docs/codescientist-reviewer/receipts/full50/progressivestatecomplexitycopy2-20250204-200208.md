# Receipt: `progressivestatecomplexitycopy2-20250204-200208`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-210301`
- Plan record: `data/all-experiments.json#experiment_list[191]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 5; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 73:

```text
\item The experiment used a relatively small number of episodes (10) and limited seeds (5)
```

Evidence, `modal-python-20250204-210301/modal-output/results.json` :

```text
searched: every numeric leaf, 72 declared recomputations, 7727 printed numbers
```

### 2. C3-N (codescientist-review-1.0)

report states '10 episodes'; results.json holds no count of 10 (nearest counts: 7, 4, 3, 1)

Report, `report/report.tex` line 33:

```text
\item 10 episodes per complexity level
```

Evidence, `modal-python-20250204-210301/modal-output/results.json` key `sum(len(complexity_levels, statistical_comparisons))`:

```text
sum(len(complexity_levels, statistical_comparisons)) = 7
```

Evidence, `modal-python-20250204-210301/modal-output/results.json` key `len(complexity_levels)`:

```text
len(complexity_levels) = 4
```

Evidence, `modal-python-20250204-210301/modal-output/results.json` key `len(statistical_comparisons)`:

```text
len(statistical_comparisons) = 3
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 17 |
| precision | 7 |
| derivable | 1 |
| not found | 1 |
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
| progressive-state-complexity | idea | located; logs show it invoked |

Action data flow (C2-ACT): applies; components reaching the action: ['StateComplexityExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10 episodes (line 33) | does not reconcile |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-210301/main.py` | `c7b359f390a1e52e` |
| `modal-python-20250204-210301/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-210301/modal-output/log.json` | `d6d4b16ea7920d8f` |
| `modal-python-20250204-210301/modal-output/results.json` | `94004b33c0fc6410` |
| `modal-python-20250204-210301/modal-output/llm-proxy/experiment-llm-usage.json` | `656be2ea854ca22a` |
| `report/report.tex` | `688045c31147eeb3` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
