# Receipt: `twostagegamegenerationcopy4followon1-20250210-093345`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250210-094442`
- Plan record: `data/all-experiments.json#experiment_list[273]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (2)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 76\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 68:

```text
However, the two-stage approach required significantly more time, averaging 29.8 seconds per generation compared to 16.9 seconds for single-stage generation - a 76\% increase in generation time.
```

Evidence, `modal-python-20250210-094442/modal-output/results.json` :

```text
searched: every numeric leaf, 38 declared recomputations, 168 printed numbers
```

### 2. C3-N (codescientist-review-1.0)

report states '20 games'; results.json holds no count of 20 (nearest counts: 2, 60, 120)

Report, `report/report.tex` line 40:

```text
We used the [model name] model for all generations. The experiment included 20 games with 3 generations per game per method (120 total generations). For each generation, we measured:
```

Evidence, `modal-python-20250210-094442/modal-output/results.json` key `distinct(raw_results[*].generation_method)`:

```text
distinct(raw_results[*].generation_method) = 2
```

Evidence, `modal-python-20250210-094442/modal-output/results.json` key `count(raw_results[generation_method=single-stage])`:

```text
count(raw_results[generation_method=single-stage]) = 60
```

Evidence, `modal-python-20250210-094442/modal-output/results.json` key `len(raw_results)`:

```text
len(raw_results) = 120
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 3 |
| precision | 6 |
| derivable | 2 |
| not found | 1 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| two-stage-game-generation | idea | located; logs show it invoked |
| Simple game template | build | not located (no top-level definition shares a name stem) |
| Game executor | build | not located (no top-level definition shares a name stem) |
| Mechanics checker | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 20 games (line 40) | does not reconcile |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250210-094442/main.py` | `cc029d54aeb143b9` |
| `modal-python-20250210-094442/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250210-094442/modal-output/log.json` | `558763665288440b` |
| `modal-python-20250210-094442/modal-output/results.json` | `e65e1d6e10987c88` |
| `modal-python-20250210-094442/modal-output/llm-proxy/experiment-llm-usage.json` | `c7de58699f1d1d68` |
| `report/report.tex` | `462b536411276942` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
