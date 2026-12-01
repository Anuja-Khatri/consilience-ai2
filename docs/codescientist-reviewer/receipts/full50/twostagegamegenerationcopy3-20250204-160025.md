# Receipt: `twostagegamegenerationcopy3-20250204-160025`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-162215`
- Plan record: `data/all-experiments.json#experiment_list[62]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (7)

### 1. C1-NOTFOUND (codescientist-review-1.0)

report states 95\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 53:

```text
\caption{Comparison of success and mechanics completion rates between single-stage and two-stage generation methods. Error bars show 95\% confidence intervals.}
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 2. C1-NOTFOUND (codescientist-review-1.0)

report states 11.7; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 61:

```text
\item Single-stage generation averaged 11.7 seconds per game
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 3. C1-NOTFOUND (codescientist-review-1.0)

report states 31.2; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 62:

```text
\item Two-stage generation averaged 31.2 seconds per game
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 4. C1-NOTFOUND (codescientist-review-1.0)

report states 83.3\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 63:

```text
\item Mechanics completion rate was 83.3\% for single-stage and 93.3\% for two-stage generation
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 5. C1-NOTFOUND (codescientist-review-1.0)

report states 83.3\%; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 72:

```text
\item Higher mechanics completion rate (93.3\% vs 83.3\%)
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 6. C1-NOTFOUND (codescientist-review-1.0)

report states 2.7; no results value, printed number or declared recomputation agrees with it

Report, `report/report.tex` line 79:

```text
\item Significantly faster (2.7x speed advantage)
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` :

```text
searched: every numeric leaf, 29 declared recomputations, 2282 printed numbers
```

### 7. C3-N (codescientist-review-1.0)

report states '5 unique games'; results.json holds no count of 5 (nearest counts: 2, 15, 30)

Report, `report/report.tex` line 38:

```text
We used the [model name] model for all generations. The pilot study generated 5 unique games with 3 generations per method (30 total generations).
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` key `distinct(<root>[*].generation_method)`:

```text
distinct(<root>[*].generation_method) = 2
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` key `count(<root>[generation_method=single])`:

```text
count(<root>[generation_method=single]) = 15
```

Evidence, `modal-python-20250204-162215/modal-output/results.json` key `len(<root>)`:

```text
len(<root>) = 30
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 1 |
| precision | 3 |
| derivable | 3 |
| not found | 6 |
| contradicted | 0 |
| excluded | 5 |

## C2 component usage

| component | kind | status |
|---|---|---|
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| two-stage-game-generation | idea | not located (no top-level definition shares a name stem) |
| Simple game template | build | not located (no top-level definition shares a name stem) |
| Game executor | build | not located (no top-level definition shares a name stem) |
| Mechanics checker | build | located; logs show it invoked |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 games (line 38) | does not reconcile |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-162215/main.py` | `d2f262dbf4c6fc16` |
| `modal-python-20250204-162215/modal-output/stdout.python.txt` | `e3b0c44298fc1c14` |
| `modal-python-20250204-162215/modal-output/log.json` | `0c95e9fb719ece08` |
| `modal-python-20250204-162215/modal-output/results.json` | `6ab5335fa05c066b` |
| `modal-python-20250204-162215/modal-output/llm-proxy/experiment-llm-usage.json` | `7f35b9fbb677b0d1` |
| `report/report.tex` | `6aaac2b861aa0943` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
