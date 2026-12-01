# Receipt: `simpleselfevaluationcopy4-20250204-180805`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **no flag found**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-194240`
- Plan record: `data/all-experiments.json#experiment_list[128]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 10 |
| precision | 10 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 6 |

## C2 component usage

| component | kind | status |
|---|---|---|
| TextWorldExpress API Example | codeblock | called in code; no runtime trace defined |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| ReAct Agent Example | codeblock | no identifiers defined |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| simple-self-evaluation | idea | not located (no top-level definition shares a name stem) |
| Modified ReAct Agent | build | located; logs show it invoked |
| Random Baseline | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): applies; components reaching the action: ['ReActAgent']

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 10  (line 16) | reconciles |
| C3-N | 10 episodes (line 44) | reconciles |
| C3-N | 10 episodes (line 79) | reconciles |
| C3-B | react (line 16) | executed |
| C3-B | random (line 16) | executed |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-194240/main.py` | `3520a5be16a4e207` |
| `modal-python-20250204-194240/modal-output/stdout.python.txt` | `ffdd46a5faaf3b2e` |
| `modal-python-20250204-194240/modal-output/log.json` | `b84dd2586b26ff5b` |
| `modal-python-20250204-194240/modal-output/results.json` | `755f1a692eb9a2d5` |
| `modal-python-20250204-194240/modal-output/llm-proxy/experiment-llm-usage.json` | `466abd7935787e81` |
| `report/report.tex` | `fc29da208810db64` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
