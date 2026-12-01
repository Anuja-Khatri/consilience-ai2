# Receipt: `simplesocialgraphscopy1-20250204-192655`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-193118`
- Plan record: `data/all-experiments.json#experiment_list[165]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-LOG (codescientist-review-1.0)

plan component 'Basic decision system' is located in main.py (evaluate_decision); none of its 2 fixed log texts appears in log.json or stdout

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[165].original_idea.research_idea_required_code_and_resources`:

```text
Basic decision system
```

Evidence, `modal-python-20250204-193118/main.py` line 243:

```text
logger.logMessage("error", f"Failed to get evaluation: {response}")
```

Evidence, `modal-python-20250204-193118/modal-output/log.json` :

```text
searched 288 log messages and stdout for: Failed to get evaluation:
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 11 |
| precision | 2 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 11 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-social-graphs | idea | located; logs show it invoked |
| Simple graph system | build | located; logs show it invoked |
| Basic decision system | build | located; logs never show it invoked |
| Evaluation system | build | not located (no top-level definition shares a name stem) |
| Test scenarios | build | not located (no top-level definition shares a name stem) |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 scenarios (line 16) | reconciles |
| C3-N | 5 scenarios (line 30) | reconciles |
| C3-N | 5 decisions (line 30) | reconciles |
| C3-N | 5 scenarios (line 71) | reconciles |
| C3-N | 25 decisions (line 71) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-193118/main.py` | `cec38521e007c509` |
| `modal-python-20250204-193118/modal-output/stdout.python.txt` | `812225adb3b06061` |
| `modal-python-20250204-193118/modal-output/log.json` | `df5f95cfaf5d8400` |
| `modal-python-20250204-193118/modal-output/results.json` | `671355e12bfe2f17` |
| `modal-python-20250204-193118/modal-output/llm-proxy/experiment-llm-usage.json` | `03f9f2f64875cb1f` |
| `report/report.tex` | `864cc06bea7538a4` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
