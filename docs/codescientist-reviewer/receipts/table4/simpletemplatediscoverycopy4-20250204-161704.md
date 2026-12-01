# Receipt: `simpletemplatediscoverycopy4-20250204-161704`

Label: **development**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-163953`
- Plan record: `data/all-experiments.json#experiment_list[68]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C3-N (codescientist-review-1.0)

report states '50 successful trajectories'; results.json holds no count of 50 (nearest counts: 38, 37, 36, 35, 34)

Report, `report/report.tex` line 40:

```text
The pilot experiment collected 50 successful trajectories for template extraction and evaluated performance across 25 test episodes. Key metrics included success rate (achieving positive reward), average score, and steps to reward.
```

Evidence, `modal-python-20250204-163953/modal-output/results.json` key `sum(len(performance.discovered[1].actions, performance.discovered[1].templates_used))`:

```text
sum(len(performance.discovered[1].actions, performance.discovered[1].templates_used)) = 38
```

Evidence, `modal-python-20250204-163953/modal-output/results.json` key `sum(len(templates[*].sequence))`:

```text
sum(len(templates[*].sequence)) = 37
```

Evidence, `modal-python-20250204-163953/modal-output/results.json` key `sum(len(performance.discovered[0].actions, performance.discovered[0].templates_used))`:

```text
sum(len(performance.discovered[0].actions, performance.discovered[0].templates_used)) = 36
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 25 |
| precision | 0 |
| derivable | 2 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| MatPlotLib Line Plot | codeblock | called in code; no runtime trace defined |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-template-discovery | idea | located; logs show it invoked |
| Template discovery module | build | located; logs show it invoked |
| Modified random agent | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['TemplateDiscoveryExperiment']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 50 trajectories (line 40) | does not reconcile |
| C3-N | 25 episodes (line 40) | reconciles |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-163953/main.py` | `8b48537e33da2d16` |
| `modal-python-20250204-163953/modal-output/stdout.python.txt` | `248817c03c0dfec8` |
| `modal-python-20250204-163953/modal-output/log.json` | `bb1207b6f75b5905` |
| `modal-python-20250204-163953/modal-output/results.json` | `8a3697826337f9a0` |
| `modal-python-20250204-163953/modal-output/llm-proxy/experiment-llm-usage.json` | `e3b0c44298fc1c14` |
| `report/report.tex` | `cb4de59c5588f2f9` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
