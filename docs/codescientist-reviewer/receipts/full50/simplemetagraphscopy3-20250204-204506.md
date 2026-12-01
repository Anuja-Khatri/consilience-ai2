# Receipt: `simplemetagraphscopy3-20250204-204506`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-215730`
- Plan record: `data/all-experiments.json#experiment_list[212]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-CB (codescientist-review-1.0)

plan names codeblock 'Non-parametric Bootstrap Resampling'; main.py calls bootstrap_resampling (line 11); results.json, stdout or log.json contains 'p_value' or 'num_resamples' is false

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[212].codeblock_names_to_use`:

```text
Non-parametric Bootstrap Resampling
```

Evidence, `modal-python-20250204-215730/main.py` line 11:

```text
Logger, llm_response, run_dot_graphviz, bootstrap_resampling,
```

Evidence, `modal-python-20250204-215730/modal-output` key `bootstrap_output`:

```text
no 'p_value' or 'num_resamples' in results.json, stdout or log.json
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 18 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 3 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace absent |
| ScienceWorld API Example | codeblock | called in code; no runtime trace defined |
| simple-meta-graphs | idea | located; logs show it invoked |
| Simple graph tracker | build | located; logs show it invoked |
| Mode selector | build | not located (no top-level definition shares a name stem) |
| Performance plotter | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['KnowledgeGraph']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5  (line 17) | reconciles |
| C3-N | 5 episodes (line 39) | reconciles |
| C3-N | 5 episodes (line 88) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-215730/main.py` | `908dcce7b56e6ff0` |
| `modal-python-20250204-215730/modal-output/stdout.python.txt` | `aebcf0fdff95cebe` |
| `modal-python-20250204-215730/modal-output/log.json` | `7f2edd1879b35bff` |
| `modal-python-20250204-215730/modal-output/results.json` | `6787f2a26488e4e7` |
| `modal-python-20250204-215730/modal-output/llm-proxy/experiment-llm-usage.json` | `263ce71ba0db2a91` |
| `report/report.tex` | `1c5b7a72816b0e04` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
