"""Construct probes for the revised W12 mechanism from processing rules, before evaluation."""
import json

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
    for start in ({"A"}, {"C"}):
        examples.append((start, "I", core.shortest_plan(config, start, "I"), True))
    for node, parents in rules.items():
        for missing in parents:
            stock = ancestors(set(parents) - {missing}) | ancestors(rules[missing])
            examples.append((stock, "local:" + node, [node], False))
    for goal, required in config["goals"].items():
        stock = ancestors(required) - set(required)
        examples.append((stock, goal, ["S"], False))

    for n, (stock, goal, symbols, good) in enumerate(examples, 1):
        ident = f"R{n:02}"
        task = core.make_task("W12", ident, stock, goal, "training")
        episode = core.Episode(config, task)
        steps = []
        for symbol in symbols:
            command = core.command(symbol, task["work_order_id"], goal)
            result = episode.step(json.dumps(command))
            steps.append({"action": result["call"], "observation": result["observation"]})
        grade = episode.grade()
        if grade["task_success"] != good:
            raise ValueError(f"Invalid W12 evidence probe {ident}")
        yield {"id": ident, "steps": steps, "terminal": grade}, core.Episode(config, task), episode.messages()
