"""Construct probes for the revised W12 mechanism from processing rules, before evaluation."""
from pathlib import Path
import json
from .workshop_histories import history

from workflow_dependency_env import core
from workflow_dependency_env.instances import load_mechanism


def recipes():
    config = load_mechanism("W12")
    rules = config["rule"]

    def ancestors(nodes):
        result = set(nodes)
        pending = list(result)
        while pending:
            node = pending.pop()
            for parent in rules[node]:
                if parent not in result:
                    result.add(parent)
                    pending.append(parent)
        return result

    examples = []
    for node, parents in rules.items():
        goal = next((key for key, required in config["goals"].items() if required == [node]), "local:" + node)
        examples.append((ancestors(parents), goal, [node, "S"], True))
    for start in ({"A", "C"}, {"C", "D"}):
        examples.append((start, "I", core.shortest_plan(config, start, "I"), True))
    for node, parents in rules.items():
        for missing in parents:
            stock = ancestors(set(parents) - {missing}) | ancestors(rules[missing])
            examples.append((stock, "local:" + node, [node], False))
    for goal, required in config["goals"].items():
        stock = ancestors(required) - set(required)
        examples.append((stock, goal, ["S"], False))

    test_file = (Path(__file__).resolve().parents[3] / "storage/workshop/suites/"
                 "w01_suite12_four_gpu6_20261109_v1/data/private/W12/TEST_TASKS.json")
    unavailable = {(frozenset(t["initial_nodes"]), t["goal_key"]) for t in json.loads(test_file.read_bytes())}
    for n, (stock, goal, symbols, good) in enumerate(examples, 1):
        if not good and symbols[-1] != "S" and (frozenset(stock), goal) in unavailable:
            goal = next("local:" + node for node in core.NODES if symbols[-1] in ancestors([node])
                        and (frozenset(stock), "local:" + node) not in unavailable)
        yield history(config, f"R{n:02}", stock, goal, symbols, good, unavailable)
