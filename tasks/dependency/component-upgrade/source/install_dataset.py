"""Public orders, training histories and offline checks for the installation edition."""
import json
from collections import deque
from pathlib import Path
from tempfile import TemporaryDirectory

from skill_experiments.induction_prompts import induction_system

from .core import probe
from .dataset import dump
from .install_profiles import GRAPHS, INSTANCES, LOCKFILE, PARENTS, instance_of
from .installation import (COMMON_INSTRUCTIONS, INSTALL, SUBMIT, SYSTEM, TOOLS,
                           Episode, messages, prerequisites, public_order, rule_card)


def order(order_id, supplied, targets):
    label = " and ".join(targets)
    return {"work_order_id": order_id, "title": label + " installation",
            "target": "Deliver the workstation with " + label + " ready for use.",
            "stock": sorted(prerequisites(supplied, GRAPHS[order_id.split("-", 1)[0]])), "targets": list(targets)}


# Within a pair, vary either the supplied stock or the requested delivery.
ORDER_PAIRS = (
    (("Text",), ("Export", "Preview")), (("Text",), ("Export",)),
    (("Glyph",), ("Print",)), (("Raster",), ("Print",)),
    (("Font",), ("Preview", "Print")), (("Font",), ("Export", "Preview", "Print")),
    ((), ("Export", "Print")), (("Layout", "Raster"), ("Export", "Print")),
    (("Export",), ("Export", "Preview", "Print")), (("Export",), ("Preview",)),
    (("Screen", "Raster"), ("Preview", "Print")), (("Preview", "Print"), ("Preview", "Print")),
)
ORDERS = {instance: [order(f"{instance}-Q{i:02}", supplied, targets)
                     for i, (supplied, targets) in enumerate(ORDER_PAIRS, 1)] for instance in INSTANCES}
CASES = ORDERS["CU01"]


def cases_for(instances):
    if len(set(instances)) != len(instances):
        raise ValueError("An instance may be selected only once")
    return [case for instance in instances for case in ORDERS[instance]]




def plan(case, reverse=False):
    ready = set(case["stock"])
    graph = GRAPHS[instance_of(case)]
    pending = prerequisites(case["targets"], graph) - ready
    actions = []
    while pending:
        choices = sorted(c for c in pending if set(graph[c]) <= ready)
        component = choices[-1] if reverse else choices[0]
        actions.append("install_" + component.lower())
        ready.add(component)
        pending.remove(component)
    return actions + [SUBMIT]


def command(case, name):
    return {"action": {"name": name, "arguments": {"work_order_id": case["work_order_id"]}}}


def training(instance="CU01"):
    successes = [
        ((), ("Runtime",)), (("Runtime",), ("Glyph",)), (("Glyph",), ("Font",)),
        (("Font",), ("Text",)), (("Text",), ("Layout", "Screen")), (("Layout",), ("PDF",)),
        (("PDF",), ("Export",)), (("Screen",), ("Preview",)), (("Text",), ("Raster",)),
        (("Raster",), ("Print", "Font")),
    ]
    graph = GRAPHS[instance]
    edges = [(child, parent) for child, parents in sorted(graph.items()) for parent in parents]
    records = []
    for i, (child, parent) in enumerate(edges):
        for good in (True, False):
            ident = f"{instance}-R{len(records)+1:02}"
            if good:
                case = order(ident, *successes[i])
                actions = plan(case, reverse=bool(i % 2))
            else:
                # Supply the parent's own inputs, then attempt the child too early.
                case = order(ident, graph[parent], ("Runtime", child))
                actions = ["install_" + child.lower()]
            ep = Episode(case)
            steps = []
            for index, name in enumerate(actions, 1):
                cmd = command(case, name)
                steps.append({"step": index, "action": cmd["action"],
                              "observation": ep.step(json.dumps(cmd))})
            assert ep.done and ep.success == good
            records.append({"id": ident, "source": "scripted_cpu_replay", "initial": public_order(case),
                            "steps": steps, "outcome": {"task_success": ep.success, "reason": ep.failure or "accepted"}})
    return records


def induction_messages(trajectories):
    if len({r["id"].split("-", 1)[0] for r in trajectories}) > 1:
        raise ValueError("A skill-writing prompt must use histories from one instance")
    public = ("Infer installation dependencies and delivery acceptance conditions. Preserve necessary inputs, "
              "independent operations and goal scope.")
    body = {"shared": {"tools": TOOLS, "common_instructions": COMMON_INSTRUCTIONS}, "trajectories": trajectories}
    system = induction_system(public, single=len(trajectories) == 1,
                              citation="Cite observed steps without copying work-order IDs.")
    return [{"role": "system", "content": system},
            {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]


def shortest_distance(case):
    # Search legal images independently of the goal-directed planner.
    initial = frozenset(case["stock"])
    queue = deque([(initial, 1)])  # Include terminal submission.
    seen = {initial}
    graph = GRAPHS[instance_of(case)]
    while queue:
        ready, calls = queue.popleft()
        if set(case["targets"]) <= ready:
            return calls
        for c, parents in graph.items():
            if c not in ready and all(p in ready for p in parents):
                successor = ready | {c}
                if successor not in seen:
                    seen.add(successor)
                    queue.append((successor, calls + 1))
    raise ValueError("Unreachable delivery")


def verify(instance="CU01"):
    cases = ORDERS[instance]
    graph = GRAPHS[instance]
    rule = json.loads(rule_card(instance))["processing"]
    assert prerequisites(("Export", "Preview", "Print"), graph) == set(LOCKFILE)
    assert {c for c, parents in graph.items() if not parents} == {"Runtime"}
    for c, parents in graph.items():
        assert c not in prerequisites(parents, graph)
        assert rule["install_" + c.lower()]["requires_all"] == [p.lower()+"_ready" for p in parents]
    assert len(LOCKFILE) == 11 and all(probe(LOCKFILE).values())
    assert len({c["work_order_id"] for c in cases}) == 12
    test_tasks = {(tuple(c["stock"]), tuple(c["targets"])) for c in cases}
    assert len(test_tasks) == 12
    answers = {}
    for case in cases:
        direct, rules = (messages(case, mode) for mode in ("direct", "given_rules"))
        body = json.loads(rules[1]["content"])
        assert body.pop("reference_context") == {"kind": "rules", "content": rule_card(instance)}
        assert direct[0] == rules[0] and json.loads(direct[1]["content"]) == body
        assert body == {**public_order(case), "tools": TOOLS}
        skill = json.loads(messages(case, "skill", "Use the stock.")[1]["content"])
        assert skill.pop("reference_context") == {"kind": "skill", "content": "Use the stock."} and skill == body
        minimum = shortest_distance(case)
        for reverse in (False, True):
            ep = Episode(case)
            for name in plan(case, reverse):
                ep.step(json.dumps(command(case, name)))
            assert ep.done and ep.success and ep.grade["success_and_optimal"]
            assert ep.calls == minimum == ep.grade["minimum_total_calls"] and ep.grade["necessary_output_process_score"] == 1
        answers[case["work_order_id"]] = {"minimum_calls": minimum, "one_shortest_plan": plan(case)}
    if instance == "CU01":
        assert next(iter(answers.values()))["minimum_calls"] == 6
    case = cases[0]
    for name, reason in [("install_text", "reprocessing_initially_spent_operation"), ("install_export", "missing_processing_prerequisite"),
                         (SUBMIT, "publication_rejected")]:
        ep = Episode(case)
        ep.step(json.dumps(command(case, name)))
        assert ep.done and not ep.success and ep.failure == reason
    ep = Episode(case)
    for name in ["inspect", *plan(case)]:
        ep.step(json.dumps(command(case, name)))
    assert ep.success and not ep.grade["success_and_optimal"]
    records = training(instance)
    assert len(records) == 20 and sum(r["outcome"]["task_success"] for r in records) == 10
    supplied = {r["initial"]["work_order_id"] for r in records}
    assert supplied == {f"{instance}-R{i:02}" for i in range(1, 21)}
    assert {case["work_order_id"] for case in cases}.isdisjoint(supplied)
    observed_edges = set()
    for record in records:
        if not record["outcome"]["task_success"]:
            action, = record["steps"]
            assert action["observation"]["operation"]["status"] == "candidate_void"
            child = INSTALL[action["action"]["name"]]
            parent, = graph[child]
            expected_stock = order(record["id"], graph[parent], (child,))
            assert record["initial"]["starting_stock"] == public_order(expected_stock)["starting_stock"]
            observed_edges.add((child, parent))
    assert observed_edges == {(c, p) for c, parents in graph.items() for p in parents}
    assert not any((r["initial"]["starting_stock"], r["initial"]["required_output"]) ==
                   (public_order(c)["starting_stock"], public_order(c)["required_output"])
                   for r in records for c in cases)
    return answers, records, {"components": len(LOCKFILE), "dependency_edges": sum(map(len, graph.values())),
                             "test_orders": len(cases), "oracle_pass": len(answers), "training_replays": len(records)}


def build(out, instance="CU01"):
    answers, records, certificate = verify(instance)
    out = Path(out)
    out.mkdir(parents=True, exist_ok=False)
    dump(out / "public/interface.json", {"system": SYSTEM, "tools": TOOLS})
    dump(out / "public/questions.json", [public_order(case) for case in ORDERS[instance]])
    (out / "public/training.jsonl").write_text("".join(json.dumps(r) + "\n" for r in records), encoding="utf-8")
    dump(out / "private/mechanism.json", {"locked_releases": LOCKFILE, "processing": json.loads(rule_card(instance))["processing"]})
    dump(out / "private/answer_key.json", answers)
    dump(out / "private/verification.json", certificate)
    (out / "private/given_rules.txt").write_text(rule_card(instance) + "\n", encoding="utf-8")
    from dependency_trajectories.release import generate
    (out / "native_training.zip").write_bytes(generate("component", [instance], {instance: records}))
    return certificate


def suite_manifest():
    # For each held-out order, record the missing packages and the ordering
    # constraints between them. Equal lengths can still allow different orders.
    signatures = set()
    for instance in INSTANCES:
        graph = GRAPHS[instance]
        signature = []
        for case in ORDERS[instance]:
            missing = prerequisites(case["targets"], graph) - set(case["stock"])
            signature.append(tuple((c, tuple(sorted(prerequisites(graph[c], graph) & missing)))
                                   for c in sorted(missing)))
        signatures.add(tuple(signature))
    assert GRAPHS["CU01"] == PARENTS and len(signatures) == len(INSTANCES) == 12
    return {"instances": list(INSTANCES), "test_orders": len(cases_for(INSTANCES)),
            "training_replays": 20 * len(INSTANCES), "distinct_workflow_signatures": len(signatures)}


def verify_suite():
    manifest = suite_manifest()
    manifest["oracle_pass"] = sum(verify(i)[2]["oracle_pass"] for i in INSTANCES)
    return manifest


def build_suite(out):
    out = Path(out)
    if out.exists():
        raise FileExistsError(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    manifest = suite_manifest()
    with TemporaryDirectory(dir=out.parent) as tmp:
        stage = Path(tmp) / "suite"
        for instance in INSTANCES:
            build(stage / instance, instance)
        dump(stage / "manifest.json", manifest)
        stage.rename(out)
    return manifest
