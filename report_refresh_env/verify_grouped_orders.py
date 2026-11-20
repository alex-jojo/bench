"""Compare exhaustive physical worksheet replays with the actor-visible dependency graph."""

import argparse
from collections import Counter
from copy import deepcopy
from graphlib import TopologicalSorter
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import re

from .core import command
from .grouped import GroupedSuite, public_order, starting_outputs
from .grouped_ledger import DIMS, Group, source_rows


def require(condition, message):
    if not condition:
        raise ValueError(message)


def graph_plans(rules, stock, target):
    """Independently walk forward through the published rules, one unit-cost layer at a time."""
    layer = [((), set(stock))]
    while layer:
        winners = {path + ("publish",) for path, inventory in layer if target in inventory}
        if winners:
            return winners
        following = []
        for path, inventory in layer:
            for tool, rule in rules.items():
                if tool in path or rule["produces"][0] in inventory:
                    continue
                if set(rule["requires_all"]) <= inventory:
                    after = inventory | set(rule["produces"])
                    if tool == "map_lines":
                        after.discard("source_rows")
                    if tool == "aggregate":
                        after.discard("mapped_rows")
                    following.append((path + (tool,), after))
        layer = following
    raise ValueError(f"No graph plan for {target} from {stock}")


def act(ep, name):
    return ep.step(json.dumps(command(name, ep.task["work_order_id"])))["observation"]["operation"]["status"]


def replay(suite, world, question, plan):
    ep = suite.session(world, question)
    events = []
    for name in plan:
        if ep.done:
            break
        events.append([name, act(ep, name)])
    require(ep.done, f"Unfinished replay: {world} {question['id']} {plan}")
    grade = ep.grade()
    outcome = ("optimal" if grade["success_and_optimal"] else
               "accepted_extra_calls" if grade["task_success"] else grade["terminal_cause"])
    return {"outcome": outcome, "steps": events}


def validate_artifact(ep):
    """Use reference postings and an independent summation for the accepted worksheet."""
    target = ep.required_output
    mapped = sorted((*r, ep.dictionary[r[2]]) for r in ep.raw)
    if target == "source_rows":
        valid = sorted(source_rows(ep.frontier)) == ep.raw and ep.classified is None
    elif target == "mapped_rows":
        valid = sorted(ep.classified) == mapped and ep.summary is None
    elif target == "store_totals":
        sums = {}
        for period, store, _, amount, line in mapped:
            k = (period, store, line)
            sums[k] = sums.get(k, 0) + amount
        valid = ep.summary == sorted((*k, value) for k, value in sums.items())
    elif target in ("account_index", "dictionary_attached"):
        codebook = ep.reference_data["source_codes_by_token"]
        codes = {row[2] for row in ep.raw}
        if target == "account_index":
            valid = set(ep.account_index) == codes and all(codebook[ep.account_index[c]] == c for c in codes)
        else:
            valid = (set(ep.bound) == set(codebook) and
                     all(ep.bound[token] == (code, ep.dictionary[code]) for token, code in codebook.items()))
    else:
        dim = target.removesuffix("_expanded")
        # Recover all amounts by the actual materialized key, ignoring unexpanded headers.
        actual = []
        for fields, node in ep.frontier:
            queue = [node]
            while queue:
                item = queue.pop()
                if isinstance(item, Group):
                    queue.extend(item.buckets.values())
                else:
                    actual.extend((fields[dim], amount) for amount in item)
        valid = sorted(actual) == sorted((r[DIMS.index(dim)], r[3]) for r in ep.raw)
    require(valid, f"Published worksheet content differs from reference for {target}")


def physical_plans(initial, *, shortest_only=True):
    """Enumerate successful processing paths, optionally stopping at the first winning depth."""
    processing = [k for k in initial.public["tools"] if k not in ("inspect", "publish")]
    layer = [((), initial)]
    winners = set()
    while layer:
        for path, ep in layer:
            branch = deepcopy(ep, {id(ep.steps): []})
            if act(branch, "publish") == "publication_accepted":
                validate_artifact(branch)
                require(branch.grade()["necessary_output_process_score"] == 1, "Incomplete process credit on delivery")
                winners.add(path + ("publish",))
        if shortest_only and winners:
            return winners
        following = []
        for path, ep in layer:
            if ep.work == 0:
                continue
            for tool in processing:
                branch = deepcopy(ep, {id(ep.steps): []})
                if act(branch, tool) == "processing_completed" and not branch.done:
                    following.append((path + (tool,), branch))
        layer = following
    require(winners, "Worksheet has no winning plan within its public budgets")
    return winners


def mandatory_processing_dependencies(rules, stock, winning_plans):
    """Find unsupplied producer-to-consumer edges traversed in every successful path."""
    edges = set()
    for before, producer in rules.items():
        new_outputs = set(producer["produces"]) - stock
        for after, consumer in rules.items():
            if new_outputs.intersection(consumer["requires_all"]) and all(
                before in path and after in path and path.index(before) < path.index(after)
                for path in winning_plans
            ):
                edges.add((before, after))
    return edges


def common_delivery(suite, worlds, question):
    """Find a shortest plan accepted on both worksheets, even if locally suboptimal."""
    left, right = (suite.session(w, question) for w in worlds)
    processing = [k for k in left.public["tools"] if k not in ("inspect", "publish")]
    layer = [((), left, right)]
    while layer:
        following = []
        for path, a, b in layer:
            if all(act(deepcopy(ep, {id(ep.steps): []}), "publish") == "publication_accepted" for ep in (a, b)):
                return path + ("publish",)
            if a.work == 0:
                continue
            for tool in processing:
                x, y = (deepcopy(ep, {id(ep.steps): []}) for ep in (a, b))
                if all(act(ep, tool) == "processing_completed" and not ep.done for ep in (x, y)):
                    following.append((path + (tool,), x, y))
        layer = following
    return None


def dependency_closure(rules):
    producer = {output: tool for tool, rule in rules.items() for output in rule["produces"]}
    deps = {tool: {producer[p] for p in rule["requires_all"] if p != "base_worksheet"}
            for tool, rule in rules.items()}
    ancestors = {}
    for tool in TopologicalSorter(deps).static_order():
        ancestors[tool] = deps[tool].union(*(ancestors[p] for p in deps[tool]))
    return frozenset((p, tool) for tool, parents in ancestors.items() for p in parents)


def audit_case(suite, worlds, question, is_conflict):
    qid, target = question["id"], question["initial"]["required_output"]
    plans, data, control_edges = {}, {}, {}
    messages = None
    for world in worlds:
        ep = suite.session(world, question)
        direct = ep.messages()
        require(messages is None or messages == direct, f"Paired public prompt differs on {world} {qid}")
        messages = direct
        given = ep.messages("rules", suite.reference(world, "workshop"))
        prompt = json.loads(given[1]["content"])
        rulebook = json.loads(prompt.pop("reference_context")["content"])
        require(set(rulebook) == {"scope", "processing", "report_forms", "planning"} and "source_register" not in prompt,
                f"Expected one instance-wide graph: {world} {qid}")
        rules = rulebook["processing"]
        require(rules == suite.rules[world], f"Rulebook differs from the instance graph: {world} {qid}")
        require(given[0] == direct[0] and prompt == json.loads(direct[1]["content"]), "Unequal conditions")
        stock = set(re.findall(r"\(([a-z_]+)\)", prompt["starting_stock"]))
        require(stock == set(ep._available_outputs()) == starting_outputs(suite.cases[world][qid]),
                f"Supplier receipt mismatch for {world} {qid}")
        winners = physical_plans(ep, shortest_only=is_conflict)
        shortest = min(map(len, winners))
        plans[world] = {path for path in winners if len(path) == shortest}
        if not is_conflict:
            control_edges[world] = mandatory_processing_dependencies(rules, stock, winners)
            first_tools = {plan[0] for plan in winners}
            require(len(first_tools) == 1, f"Control has alternative successful first tools: {world} {qid}")
        require(plans[world] == graph_plans(rules, stock, target), f"Rules/runtime mismatch for {world} {qid}")
        require(len(next(iter(plans[world]))) == ep.minimum_calls, f"Scoring minimum mismatch for {world} {qid}")
        example = min(plans[world])
        data[world] = {"minimum_calls": ep.minimum_calls, "optimal_plans": sorted(plans[world]),
                       "reference_replay": replay(suite, world, question, example)}
    left, right = worlds
    common = plans[left] & plans[right]
    identical = plans[left] == plans[right]
    require(not common if is_conflict else identical, f"Wrong optimal-plan sets for {worlds} {qid}")
    control_evidence = {}
    if not is_conflict:
        mandatory = control_edges[left] & control_edges[right]
        require(mandatory, f"Control lacks two required, ordered processing steps in both instances: {worlds} {qid}")
        control_evidence["required_processing_dependencies"] = sorted(mandatory)
        control_evidence["required_first_processing_tool"] = next(iter(common))[0]
    for world, other in ((left, right), (right, left)):
        outcomes = Counter()
        for plan in sorted(plans[world]):
            result = replay(suite, other, question, plan)
            require((plan in common) == (result["outcome"] == "optimal"), "Cross-replay mismatch")
            outcomes[result["outcome"]] += 1
            if plan not in common:
                data[world].setdefault("cross_witness", {"plan": plan, "on_partner": result})
        data[world]["all_cross_replays_on_partner"] = dict(outcomes)
    kind = "disjoint_optima" if is_conflict else "shared_control"
    joint_plan = min(common) if common else common_delivery(suite, worlds, question)
    require(not is_conflict or joint_plan is None, f"Generic delivery strategy for conflict {worlds} {qid}")
    if joint_plan:
        require(all(replay(suite, w, question, joint_plan)["outcome"] in ("optimal", "accepted_extra_calls")
                    for w in worlds), "Shared delivery failed replay")
    return {"id": qid, "type": kind, "required_output": target, "starting_outputs": sorted(stock),
            "shared_optimal_plans": sorted(common), "shortest_shared_delivery": joint_plan,
            "instances": data, **control_evidence}


def verify_blind_first_steps(suite, report):
    """Try another instance's winning first tool under identical actor-visible inputs."""
    groups = {}
    for pair, details in report.items():
        for case in details["cases"]:
            if case["type"] != "shared_control":
                continue
            for world in pair.split("-"):
                question = next(q for q in suite.questions(world) if q["id"] == case["id"])
                episode = suite.session(world, question)
                direct = episode.messages()
                observation = episode.step(json.dumps(command("inspect", episode.task["work_order_id"])))["observation"]
                # Inspection consumes a call but reveals no header order.
                inputs = json.dumps([direct, episode.observation_message(observation)])
                group = groups.setdefault(inputs, {})
                group.setdefault(case["required_first_processing_tool"], []).append((world, question))
    evidence = []
    for inputs, by_tool in groups.items():
        require(len(by_tool) >= 2, "The public prompt or inspection identifies the control's first tool")
        witnesses = []
        for tool, entries in by_tool.items():
            wrong = next(other for other in by_tool if other != tool)
            witness = by_tool[wrong][0][0]
            for world, question in entries:
                failed = replay(suite, world, question, [wrong])
                require(failed["outcome"] == "missing_processing_prerequisite",
                        f"Counterfactual first tool did not fail: {world} {question['id']} {wrong}")
                witnesses.append({"instance": world, "order": question["id"], "required_first_tool": tool,
                                  "other_instance": witness, "other_first_tool": wrong, "replay": failed})
        evidence.append({"input_sha256": sha256(inputs.encode()).hexdigest(),
                         "counts_by_first_tool": {k: len(v) for k, v in by_tool.items()},
                         "counterfactuals": witnesses})
    return evidence


def verify(out_dir=None):
    suite = GroupedSuite()
    worlds = suite.instances()
    layouts = {tuple(tuple(layer) for layer in config["layers"]) for config in suite.configs.values()}
    require(layouts == set(permutations((dim,) for dim in DIMS)), "Incomplete ledger layout coverage")
    closures = {dependency_closure(suite.rules[w]) for w in worlds}
    require(len(closures) == len(worlds) == 12, "Non-distinct processing graphs")
    require(sorted(w for pair in suite.pairs for w in pair.split("-")) == sorted(worlds),
            "Every instance must belong to exactly one pair")
    report, public = {}, {}
    count = Counter()
    for pair, cases in suite.pairs.items():
        members = pair.split("-")
        require(suite.configs[members[0]]["layers"] == suite.configs[members[1]]["layers"],
                f"Paired expansion orders differ: {pair}")
        questions = suite.questions(members[0])
        require(questions == suite.questions(members[1]), f"Different paired orders for {pair}")
        require(questions == [public_order(c) for c in cases], f"Published orders differ from case definitions: {pair}")
        require([q["id"] for q in questions] == [f"T{i:02d}" for i in range(1, 13)], f"Invalid IDs for {pair}")
        signatures = {(frozenset(c["supplied"]), c["required_output"], c.get("batch", "monthly")) for c in cases}
        require(len(signatures) == 12, f"Duplicated order state and goal for {pair}")
        records = [audit_case(suite, members, q, i < 8) for i, q in enumerate(questions)]
        counts = Counter(r["type"] for r in records)
        require(counts["shared_control"] == 4 and counts["disjoint_optima"] == 8, f"Invalid coverage for {pair}")
        counts["no_common_delivery"] = sum(r["shortest_shared_delivery"] is None for r in records)
        report[pair] = {"counts": dict(counts), "cases": records}
        public[pair] = questions
        count.update(counts)
    orders = sum(len(r["instances"]) for pair in report.values() for r in pair["cases"])
    cross_replays = sum(sum(item["all_cross_replays_on_partner"].values()) for pair in report.values()
                        for case in pair["cases"] for item in case["instances"].values())
    control_depths = Counter(item["minimum_calls"] - 1 for pair in report.values() for case in pair["cases"]
                             if case["type"] == "shared_control" for item in case["instances"].values())
    blind_groups = verify_blind_first_steps(suite, report)
    summary = {"instances": len(worlds), "distinct_graphs": len(closures), "orders_replayed": orders,
               "optimal_plans_cross_replayed": cross_replays, "model_calls": 0,
               "conflict_orders": 2 * count["disjoint_optima"],
               "general_orders": 2 * count["shared_control"],
               "general_orders_by_minimum_processing_steps": dict(sorted(control_depths.items())),
               "blind_input_groups": len(blind_groups),
               "controls_with_indistinguishable_counterfactual": sum(len(g["counterfactuals"]) for g in blind_groups),
               "max_correct_blind_first_steps": sum(max(g["counts_by_first_tool"].values()) for g in blind_groups),
               "paired_questions": dict(count),
               "pairs": {p: v["counts"] for p, v in report.items()}}
    if out_dir:
        out_dir = Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        hashes = {p.name: sha256(p.read_bytes()).hexdigest() for p in suite.artifacts()}
        for name, obj in (("instance_graphs", {w: json.loads(suite.reference(w, "workshop"))["processing"] for w in worlds}),
                          ("cpu_verification", {"summary": summary, "sha256": hashes, "pairs": report,
                                               "blind_first_step_evidence": blind_groups}),
                          ("public_orders", {"common_instructions": suite.public["common_instructions"],
                                             "tools": suite.public["tools"], "pairs": public})):
            (out_dir / (name + ".json")).write_text(json.dumps(obj, indent=2) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, help="Write public orders and the independent CPU replay report.")
    print(json.dumps(verify(parser.parse_args().out), indent=2))
