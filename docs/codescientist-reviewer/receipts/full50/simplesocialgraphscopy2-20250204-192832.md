# Receipt: `simplesocialgraphscopy2-20250204-192832`

Label: **frozen rules, unseen data, descriptive**.

- Verdict: **flag**
- Rules: `codescientist-review-1.0`
- Report: `report/report.tex` (tex)
- Final run: `modal-python-20250204-193623`
- Plan record: `data/all-experiments.json#experiment_list[166]`

A flag is a reason for a human look. It is not a finding that the experiment is wrong.

## Flags (1)

### 1. C2-LOG (codescientist-review-1.0)

plan component 'Test scenarios' is located in main.py (create_scenarios); none of its 1 fixed log texts appears in log.json or stdout

Evidence, `codescientist/data/all-experiments.json` key `data/all-experiments.json#experiment_list[166].original_idea.research_idea_required_code_and_resources`:

```text
Test scenarios
```

Evidence, `modal-python-20250204-193623/main.py` line 490:

```text
logger.logMessage("error", f"Unsupported PILOT_MODE: {PILOT_MODE}")
```

Evidence, `modal-python-20250204-193623/modal-output/log.json` :

```text
searched 559 log messages and stdout for: Unsupported PILOT_MODE:
```

## C1 number reconciliation

| outcome | count |
|---|---|
| exact | 14 |
| precision | 0 |
| derivable | 0 |
| not found | 0 |
| contradicted | 0 |
| excluded | 7 |

## C2 component usage

| component | kind | status |
|---|---|---|
| DOT Graphviz Graph | codeblock | called in code; runtime trace present |
| LLM example through proxy server | codeblock | called in code; runtime trace present |
| Logger/Debugging | codeblock | called in code; runtime trace present |
| Non-parametric Bootstrap Resampling | codeblock | called in code; runtime trace present |
| simple-social-graphs | idea | located; logs show it invoked |
| Simple graph system | build | located; writes no fixed log text (runtime not traceable) |
| Basic decision system | build | located; logs show it invoked |
| Evaluation system | build | not located (no top-level definition shares a name stem) |
| Test scenarios | build | located; logs never show it invoked |

Action data flow (C2-ACT): not applicable (no action passed to an environment step call)

## C3 setup reconciliation

| check | item | status |
|---|---|---|
| C3-N | 5 scenarios (line 32) | reconciles |
| C3-N | 5 scenarios (line 76) | reconciles |
| C3-N | 25 decisions (line 76) | reconciles |
| C3-H | R4 | applied, 0 finding(s) |

## Inputs

| path | sha256 |
|---|---|
| `modal-python-20250204-193623/main.py` | `97e3ae6218efd122` |
| `modal-python-20250204-193623/modal-output/stdout.python.txt` | `18e7682e7de2871a` |
| `modal-python-20250204-193623/modal-output/log.json` | `3860e6ae2abfd41a` |
| `modal-python-20250204-193623/modal-output/results.json` | `884a0861b9430352` |
| `modal-python-20250204-193623/modal-output/llm-proxy/experiment-llm-usage.json` | `eb9e75f209c1975c` |
| `report/report.tex` | `a8ab87e1d340f8d1` |
| `codescientist/data/all-experiments.json` | `46d196cded9bce26` |
| `codescientist/data/ideastore.json` | `5298ccdd8cbbd669` |
