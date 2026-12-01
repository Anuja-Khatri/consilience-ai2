"""Synthetic CodeScientist experiment directories with planted defects.

``build(root, name)`` writes one experiment directory and returns its path; ``plan_repo``
writes the matching structured plan files. Each defect changes one thing in a clean
control, so the test can assert that exactly the planted rule fires. Everything here is
synthetic and true by construction.
"""

from __future__ import annotations

import json
from pathlib import Path

RUN = "modal-python-20250101-000000"

AGENT_CODE = '''import random
from experiment_common_library import Logger, llm_response, bootstrap_resampling

logger = Logger()
N_EPISODES = 10


class GraphMemory:
    def __init__(self):
        self.edges = {}

    def update(self, observation):
        logger.logMessage("info", f"Updating graph memory from observation {len(observation)}")
        for word in observation.split():
            self.edges[word] = self.edges.get(word, 0) + 1

    def best(self, actions):
        return max(actions, key=lambda a: self.edges.get(a, 0))


def choose_action(memory, actions):
    return memory.best(actions)


def run_episode(env, use_graph, seed):
    obs, info = env.reset(seed=seed)
    memory = GraphMemory()
    score = 0.0
    for step in range(20):
        memory.update(obs)
        if use_graph:
            action = choose_action(memory, info["validActions"])
        else:
            action = random.choice(info["validActions"])
        obs, score, done, info = env.step(action)
        if done:
            break
    ok, text = llm_response("Summarise the episode", "gpt-4o-mini")
    return score


def main(env):
    logger.logMessage("info", "Starting experiment in PILOT mode")
    base = [run_episode(env, False, s) for s in range(N_EPISODES)]
    exp = [run_episode(env, True, s) for s in range(N_EPISODES)]
    diffs = [e - b for e, b in zip(exp, base)]
    stats = bootstrap_resampling(diffs, sum(base) / len(base), sum(exp) / len(exp))
    print(stats)


main(None)
'''

# The graph-agent mirror (paper's own example): the memory is built and logged, but the
# action is random in both conditions.
ACT_CODE = AGENT_CODE.replace(
    '''        if use_graph:
            action = choose_action(memory, info["validActions"])
        else:
            action = random.choice(info["validActions"])''',
    '''        action = random.choice(info["validActions"])''')

# The component is built but never called, so its log line never appears.
LOG_CODE = AGENT_CODE.replace("        memory.update(obs)\n", "")

HARD_CODE = AGENT_CODE.replace("    print(stats)\n",
                               "    print(stats)\n    print('accuracy', 0.873)\n")

BASE = [0.1, 0.2, 0.2, 0.3, 0.1, 0.2, 0.3, 0.2, 0.2, 0.2]
EXP = [0.5, 0.4, 0.4, 0.5, 0.4, 0.5, 0.4, 0.5, 0.4, 0.5]


def results() -> dict:
    return {
        "pilot_mode": "PILOT",
        "config": {"num_episodes": 10, "max_steps": 20},
        "scores": {"random": BASE, "graph": EXP},
        "statistics": {"mean_baseline": 0.2, "mean_experimental": 0.45, "p_value": 0.0012,
                       "dataset_size": 10, "num_resamples": 10000},
    }


REPORT = r"""\documentclass{article}
\begin{document}
\title{Graph memory for text games}
\begin{abstract}
We test whether a graph memory agent improves game score over a random baseline in a
pilot study (n = 10 episodes). The graph agent reached a mean score of 0.45, against 0.20
for the random baseline, a difference of 0.25 (p = 0.0012).
\end{abstract}
\section{Results}
Baseline mean score: 0.20. Experimental mean score: 0.45. The graph agent scored higher
in 10 episodes.
\end{document}
"""


def _log(messages: list[str]) -> str:
    return json.dumps([{"type": "info", "runtime_sec": float(i), "message": m}
                       for i, m in enumerate(messages)], indent=2)


DEFECTS = ("clean", "clean_rows", "c1_notfound", "c1_contra", "c2_cb", "c2_log", "c2_act",
           "c3_n", "c3_b", "c3_o", "c3_h", "undecidable")


def build(root: Path, name: str) -> Path:
    d = root / name
    out = d / RUN / "modal-output"
    out.mkdir(parents=True)
    (d / "report").mkdir()
    (out / "to_save").mkdir()
    (out / "llm-proxy").mkdir()
    (d / "history.json").write_text(json.dumps({"metadata": {"current_pilot_mode": "PILOT"}}))
    code, res, report = AGENT_CODE, results(), REPORT
    msgs = ["Starting experiment in PILOT mode"] + \
        [f"Updating graph memory from observation {k}" for k in (31, 28, 40)]
    requests = 20
    if name == "clean_rows":
        return _rows(d, out)
    if name == "c1_notfound":
        report = report.replace("in 10 episodes.", "in 10 episodes, with a success rate of "
                                "73.5\\%.")
    elif name == "c1_contra":
        report = report.replace("Experimental mean score: 0.45.", "Experimental mean score: "
                                "0.38.")
    elif name == "c2_cb":
        requests = 0
    elif name == "c2_log":
        code = LOG_CODE
        msgs = msgs[:1]
    elif name == "c2_act":
        code = ACT_CODE
    elif name == "c3_n":
        report = report.replace("(n = 10 episodes)", "(n = 30 episodes)")
    elif name == "c3_b":
        report = report.replace("The graph agent scored higher",
                                "We also compared against a ReAct baseline. The graph agent "
                                "scored higher")
    elif name == "c3_o":
        res["train_items"] = ["kitchen-1", "kitchen-2", "pantry-3"]
        res["test_items"] = ["pantry-3", "garden-4"]
    elif name == "c3_h":
        code = HARD_CODE
        report = report.replace("in 10 episodes.", "in 10 episodes, with an accuracy of "
                                "87.3\\%.")
    (d / RUN / "main.py").write_text(code)
    if name != "undecidable":
        (out / "results.json").write_text(json.dumps(res, indent=2))
    (out / "log.json").write_text(_log(msgs))
    stdout = "PILOT done\n"
    if name == "c3_h":
        stdout += "accuracy 0.873\n"
    if name == "undecidable":
        stdout += "{'p_value': 0.0012, 'num_resamples': 10000}\n"
    (out / "stdout.python.txt").write_text(stdout)
    (out / "llm-proxy" / "experiment-llm-usage.json").write_text(json.dumps(
        {"usage": {"gpt-4o-mini": {"number_of_requests": requests}}}))
    (d / "report" / "report.tex").write_text(report)
    return d


ROWS_CODE = '''import json
from experiment_common_library import Logger
logger = Logger()


class ValueAdvisor:
    def suggest(self, target):
        logger.logMessage("info", f"Advisor suggesting values for target {target}")
        return round(target, -1)


def main():
    adv = ValueAdvisor()
    rows = []
    for t in [12, 18, 33, 47, 51, 62, 74, 86]:
        for method in ("advisor", "nearest"):
            v = adv.suggest(t) if method == "advisor" else t
            rows.append({"target": t, "method": method, "within_tolerance": abs(v - t) < 3})
    json.dump(rows, open("results.json", "w"))


main()
'''


def _rows(d: Path, out: Path) -> Path:
    rows = []
    for t in [12, 18, 33, 47, 51, 62, 74, 86]:
        for method in ("advisor", "nearest"):
            v = round(t, -1) if method == "advisor" else t
            rows.append({"target": t, "method": method, "within_tolerance": abs(v - t) < 3})
    (d / RUN / "main.py").write_text(ROWS_CODE)
    (out / "results.json").write_text(json.dumps(rows, indent=2))
    (out / "log.json").write_text(_log(["Advisor suggesting values for target 12"]))
    (out / "stdout.python.txt").write_text("")
    (out / "llm-proxy" / "experiment-llm-usage.json").write_text(json.dumps({"usage": {}}))
    (d / "report" / "report.tex").write_text(r"""\documentclass{article}
\begin{document}
\begin{abstract}
We compare a value advisor with a nearest-value method on 8 targets. The advisor was
within tolerance for 50\% of targets and the nearest method for 100\%.
\end{abstract}
The advisor succeeded on 4 of 16 rows, a gap of 50 percentage points.
\end{document}
""")
    return d


def plan_repo(root: Path, names: list[str]) -> Path:
    """data/all-experiments.json and data/ideastore.json for the synthetic directories."""
    repo = root / "plans"
    (repo / "data").mkdir(parents=True)
    exps = []
    for n in names:
        if n == "clean_rows":
            idea = {"research_idea_name": "value-advisor", "research_idea_required_code_and_resources": [
                {"name": "Value advisor", "where": "build", "description": "x"}]}
            cbs = ["Logger/Debugging"]
        else:
            idea = {"research_idea_name": "graph-memory-agent",
                    "research_idea_required_code_and_resources": [
                        {"name": "Graph Memory", "where": "build", "description": "x"},
                        {"name": "Logger", "where": "existing codeblock", "description": "x"}]}
            cbs = ["Logger/Debugging", "LLM example through proxy server",
                   "Non-parametric Bootstrap Resampling", "TextWorldExpress API Example"]
        exps.append({"experiment_path": f"generated-experiments/{n}/", "idea_id": f"idea-{n}",
                     "codeblock_names_to_use": cbs, "original_idea": idea})
    (repo / "data" / "all-experiments.json").write_text(json.dumps(
        {"metadata": {}, "experiment_list": exps}))
    (repo / "data" / "ideastore.json").write_text(json.dumps([]))
    return repo
