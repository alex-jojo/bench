"""Select distinct diagnostic training orders and execute them on the Floor Plan backend."""
from collections import Counter
from functools import lru_cache
import json
from typing import NamedTuple

from .inference import MASKS, conventions, enabled, routes, stock
from .protocol import STAGES, TARGETS, ProtocolOrder, cases_for, processing_rules


class Probe(NamedTuple):
    supplied: frozenset
    goal: str
    actions: tuple
    success: bool
    evidence: set


def designs(office):
    rules = processing_rules(office)
    alternatives = conventions()
    reachable = routes(rules, frozenset({"source_sheets"}))
    held_out = set()
    for case in cases_for(office):
        episode = ProtocolOrder(office, case)
        held_out.add((stock(episode.order), episode.required_output))

    @lru_cache(maxsize=None)
    def witnesses(before, action, legal):
        return {("convention", n) for n, other in enumerate(alternatives)
                if enabled(other, action, before) != legal}

    candidates = []
    required_by_goal = {goal: {goal} for goal in TARGETS}
    required_by_goal["complete_model"] = {"floor_slabs", "walls_with_openings"}
    for initial in reachable:
        paths = routes(rules, initial)
        minimum = {goal: min(len(path) for state, path in paths.items() if required <= state)
                   for goal, required in required_by_goal.items()}
        for final, path in paths.items():
            if not 3 <= len(path) <= 7:
                continue
            state = initial
            observed = {("process", name) for name in path}
            for name in path:
                observed.update(witnesses(state, name, True))
                state = state.union(rules[name]["produces"])
            for goal, required in required_by_goal.items():
                if (initial, goal) in held_out or required <= initial:
                    continue
                accepted = required <= final
                exclusions = {("delivery", goal, mask) for mask in MASKS if (mask <= final) != accepted}
                if not accepted or len(path) == minimum[goal]:
                    candidates.append(Probe(initial, goal, (*path, "publish"), accepted,
                                       observed | exclusions | {("submit", goal, accepted)}))
                if accepted:
                    continue
                for name in STAGES:
                    if not enabled(rules, name, final) and witnesses(final, name, False):
                        candidates.append(Probe(initial, goal, (*path, name), False,
                                           observed | witnesses(final, name, False)))

    # Cover observable rule differences first, then vary goals and call counts.
    remaining = set().union(*(probe.evidence for probe in candidates))
    used = set()
    counts = Counter()
    goals = Counter()
    lengths = Counter()
    selected = []
    def priority(probe):
        return (len(remaining & probe.evidence), -goals[probe.goal, probe.success],
                -lengths[len(probe.actions)], -counts[probe.success])

    for _ in range(20):
        eligible = (probe for probe in candidates
                    if (probe.supplied, probe.goal) not in used and counts[probe.success] < 10)
        probe = max(eligible, key=priority)
        remaining -= probe.evidence
        used.add((probe.supplied, probe.goal))
        counts[probe.success] += 1
        goals[probe.goal, probe.success] += 1
        lengths[len(probe.actions)] += 1
        selected.append(probe)
    return selected


def recipes(office):
    for number, probe in enumerate(designs(office), 1):
        ident = f"R{number:02}"
        ep = ProtocolOrder.training_order(office, ident, probe.goal, probe.supplied)
        steps = []
        for turn, name in enumerate(probe.actions, 1):
            action = {"name": name, "arguments": {"work_order_id": ep.order["work_order_id"]}}
            transition = ep.step(json.dumps({"action": action}))
            # Match the grouped ledger history schema without exposing private diagnostics.
            steps.append({"step": turn, "action": action, "observation": transition["observation"],
                          "reward": transition["backend_transition_author_only"]["reward"]})
        if not ep.done or ep.grade()["task_success"] != probe.success:
            raise ValueError(f"Floor-plan training replay failed in {office}/{ident}")
        record = {"id": ident, "instance_id": office, "initial": ep.order, "steps": steps,
                  "source": "scripted_cpu_replay", "outcome": {"task_success": probe.success}}
        yield record, ProtocolOrder.training_order(office, ident, probe.goal, probe.supplied), ep.messages()
