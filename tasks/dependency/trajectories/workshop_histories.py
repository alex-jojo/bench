"""Execute training work orders while preserving their prerequisite and acceptance probes."""
from hashlib import sha256
from itertools import combinations
import json

from workflow_dependency_env import core


def prefixes(config, supplied):
    # A closed subset can be provided at opening; build the remaining stock on the bench.
    for size in range(len(supplied) + 1):
        for kept in combinations(sorted(supplied), size):
            ready = set(kept)
            if any(not set(config["rule"][node]) <= ready for node in ready):
                continue
            actions = []
            while ready != supplied:
                node = next(n for n in sorted(supplied - ready) if set(config["rule"][n]) <= ready)
                ready.add(node)
                actions.append(node)
            yield set(kept), actions


def history(config, ident, supplied, goal, actions, good, unavailable):
    supplied = set(supplied)
    candidates = []
    handoffs = [(initial, prefix + list(actions)) for initial, prefix in prefixes(config, supplied)]
    # A later handoff can also supply the first part of a solved route. The
    # terminal probe stays unchanged, including its inventory at submission.
    if good:
        ready = supplied.copy()
        for i, node in enumerate(actions[:-1], 1):
            ready.add(node)
            handoffs.append((ready.copy(), list(actions[i:])))
    for initial, path in handoffs:
        if (frozenset(initial), goal) in unavailable:
            continue
        if len(path) == 1:
            # Preserve the planned failure after checking one independent station.
            for n in core.NODES:
                if n not in initial and n != path[0] and set(config["rule"][n]) <= initial:
                    candidates.append((initial, ["inspect", n, "inspect", *path]))
        elif len(path) == 2:
            candidates.append((initial, ["inspect", path[0], "inspect", path[1]]))
        elif len(path) == 3:
            candidates.append((initial, [path[0], "inspect", *path[1:]]))
        elif len(path) <= 8:
            candidates.append((initial, path))

    # Vary the amount of stock built in the episode while retaining its diagnostic operation.
    length = max(len(actions), 4 + (int(ident[1:]) - 1) % 5)
    candidates.sort(key=lambda item: (item[1].count("inspect"), abs(len(item[1]) - length)))
    for initial, path in candidates:
        task = core.make_task(config["instance"], ident, initial, goal, "training")
        episode = core.Episode(config, task)
        steps = []
        for i, symbol in enumerate(path, 1):
            cmd = ({"action": {"name": "inspect", "arguments": {"work_order_id": task["work_order_id"]}}}
                   if symbol == "inspect" else core.command(symbol, task["work_order_id"], goal))
            event = episode.step(json.dumps(cmd))
            steps.append({"step": i, "action": event["call"], "observation": event["observation"],
                          "reward": event["backend_transition_author_only"]["reward"]})
            if episode.done:
                break
        if len(steps) != len(path) or not episode.done or episode.grade()["task_success"] != good:
            continue
        terminal = {k: v for k, v in episode.grade().items()
                    if k not in ("initial_spent_operations", "episode_completed_operations")}
        row = {"id": ident, "synthetic": True, "source": "actual_configurable_CPU_backend_reference_execution",
               "model_calls": 0, "contains_model_reasoning": False,
               "initial": core.expand_initial(core.public_initial(task)), "steps": steps, "terminal": terminal}
        unavailable.add((frozenset(initial), goal))
        return row, core.Episode(config, task), episode.messages()
    raise ValueError(f"No qualifying training demonstration for {config['instance']}/{ident}")


def recipes(config, tests, designs):
    unavailable = {(frozenset(q["initial_nodes"]), q["goal_key"]) for q in tests}
    for i, design in enumerate(designs, 1):
        yield history(config, f"R{i:02}", design["stock"], design["goal"], design["actions"], i <= 10, unavailable)


def compact_files(directory, world, records):
    target = directory / "public/instances" / world
    raw = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records).encode()
    contract = {"schema": "workshop_long_training_v1", "instance": world, "count": len(records),
                "success": 10, "failure": 10, "calls": sum(len(r["steps"]) for r in records),
                "trajectory_sha256": sha256(raw).hexdigest(), "global_completion_table_visible": False,
                "model_reasoning_present": False, "source": records[0]["source"]}
    return {target / "TRAINING20.jsonl": raw,
            target / "TRAINING_CONTRACT.json": (json.dumps(contract, indent=2) + "\n").encode()}
