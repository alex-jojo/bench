"""Build one isolated BR01 fixture by replaying frozen synthetic action plans."""
import argparse
import copy
import hashlib
import json
from pathlib import Path

from .catalog import tool_schema
from .core import Session, answer_fields, resolve
from .reference import execute


def save(root, name, value, jsonl=False):
    target = root / name
    target.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in value) if jsonl else json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    target.write_text(text, encoding="utf-8")


def replay(world, task, actions, budget=32, training=True):
    session = Session(world, task, budget, training=training)
    for a in actions:
        e = session.step(a["tool"], a["arguments"])
        if not e["observation"]["ok"]:
            raise AssertionError(e)
    return session


def goal_only(task):
    inputs = task["inputs"]
    request = (
        f"Under the company's outbound traceability rules, find the actual shipping warehouse for customer {inputs['customer_name']} in {inputs['region']} "
        f"for SKU {inputs['sku']}, and the work email of the person on outbound duty at that warehouse at {inputs['at']}. "
        "Submit order_id, warehouse_id, person_id and email."
    )
    return {**task, "request": request}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--version", choices=("BR01_v1", "BR01_v2"), default="BR01_v2")
    args = parser.parse_args()
    if args.out.exists() and any(args.out.iterdir()):
        raise FileExistsError("use an empty new output directory")
    seed = json.loads(args.seed.read_text(encoding="utf-8"))
    world, task = seed["training_world"], seed["task"]
    test_inputs = seed["test_inputs"]
    if args.version == "BR01_v2":
        task = goal_only(task)
        test_inputs = [{**row, "task": goal_only(row["task"])} for row in test_inputs]
    config = {"version": args.version, "progress_scheme": "eleven_equal_information_milestones_v1",
              "training_budget": 32, "test_budget": 14, "model_calls": 0,
              "training_worlds": 1, "training_trajectories": 20, "test_cases": len(test_inputs),
              "seed_sha256": hashlib.sha256(args.seed.read_bytes()).hexdigest(), "historical_sources": seed["sources"]}
    traces, annotations, outcomes = [], {}, []
    for old in seed["old_traces"]:
        session = replay(world, task, [e["action"] for e in old["steps"]])
        assert session.done and session.success == old["final"]["task_success"]
        assert session.termination_reason == old["final"]["termination_reason"]
        assert [e["observation"] for e in session.events] == [e["observation"] for e in old["steps"]]
        entry = {"id": old["id"], "synthetic": True, "model_calls": 0, "contains_native_thinking": False,
                 "source_type": "researcher_specified_strategy_environment_replay", "task": task,
                 "steps": session.events, "final": {"task_success": session.success, "points": len(session.scorer.reached),
                 "progress": round(len(session.scorer.reached) / 11, 6), "termination_reason": session.termination_reason}}
        traces.append(entry)
        note = copy.deepcopy(seed["old_annotations"][old["id"]])
        note["milestones_by_step"] = session.author_events
        note["branches"] = []
        meta = seed["old_plan_structure"].get(old["id"], {})
        if session.success:
            for group in meta.get("noise_groups", []):
                indices = set(group["source_steps"])
                deleted = replay(world, task, [e["action"] for i, e in enumerate(session.events, 1) if i not in indices])
                assert deleted.success
                points = sum(session.events[i - 1]["reward"] for i in indices)
                note["branches"].append({"source_steps": sorted(indices), "old_kind": group["kind"],
                                          "classification": "X_zero_reward_removable" if points == 0 else "informative_optional",
                                          "new_points": points, "deletion_preserves_success": True})
        annotations[old["id"]] = note
        outcomes.append({"id": old["id"], "calls": len(session.events), **entry["final"]})
    save(args.out, "manifest.json", config)
    save(args.out, "public/tools.json", tool_schema())
    save(args.out, "public/training/task.json", task)
    save(args.out, "public/training/trajectories.jsonl", traces, jsonl=True)
    save(args.out, "public/test/questions.jsonl", [{"id": r["id"], "task": r["task"], "tool_call_budget": 14} for r in test_inputs], jsonl=True)
    save(args.out, "private/worlds.json", {"training": world, **seed["test_worlds"]})
    save(args.out, "private/answers.json", {"training": resolve(world, task), **{r["id"]: resolve(seed["test_worlds"][r["id"]], r["task"]) for r in test_inputs}})
    save(args.out, "private/annotations.json", annotations)
    save(args.out, "private/seed.json", seed)
    save(args.out, "private/outcomes.json", sorted(outcomes, key=lambda r: r["id"]))
    examples = {}
    for label, options in [("clean_success", {}), ("noisy_success", {"noise": True}), ("broad_success", {"broad": True})]:
        session = execute(Session(world, task, 32, training=True), **options)
        assert session.success and len(session.scorer.reached) == 11
        examples[label] = session.events
        save(args.out, "examples/" + label + ".json", session.events)
    for ident, label in [("R01", "wrong_answer"), ("R10", "budget_exhausted")]:
        trace = next(t for t in traces if t["id"] == ident)
        save(args.out, "examples/" + label + ".json", trace["steps"])
    md = ["# BR01 equal-weight prototype preview", "", "Author reference and scripted replays. Zero model calls.", "", "## Current training task", "", task["request"], "", "## Complete success with a redundant query", "", "| Step | Tool | Points added | Total |", "|---|---|---:|---:|"]
    for e in examples["noisy_success"]:
        md.append(f"| {e['step']} | {e['action']['tool']} | {e['reward']} | {e['cumulative_reward']}/11 |")
    md += ["", "After the manager lookup, the email query uses the person_id from the active shift.", "", "## Twenty attempts", "", "| Attempt | Calls | Score | Success | Termination |", "|---|---:|---:|---|---|"]
    for r in sorted(outcomes, key=lambda r: r["id"]):
        md.append(f"| {r['id']} | {r['calls']} | {r['points']}/11 | {r['task_success']} | {r['termination_reason']} |")
    md += ["", "## Data visibility", "", "Use public/training for induction and public/test for held-out execution. Examples, private files, this guide and the reference program are author materials.", "", "Historical worlds and action plans are rescored. Optional branches that first reveal useful information are labeled informative_optional. X denotes removable zero-point branches.", "", "The design allows 32 training calls and 14 test calls. These are program checks."]
    (args.out / "PREVIEW.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    provenance = {"code_references": [{"project": "SkillEvolBench", "revision": "9e3daa339987c3cfa624121e1be442593a53d43c", "borrowed": "mock Python tools, resettable state and structured TRACE pattern; no upstream code copied"},
                                    {"project": "SkillLearnBench", "revision": "726e1f79b96b0cb3d729d0e55a1c847e0b5353ae", "borrowed": "enterprise entity/data organization as design reference; no upstream data copied"}],
                  "implementation": "standalone standard-library implementation derived from this workspace's author prototype",
                  "schema": "OrderLine and Shipment.order_line_ids are the small BR01 schema; not a full CRM product", "model_calls": 0}
    save(args.out, "PROVENANCE.json", provenance)
    print(json.dumps({"built": str(args.out), "trajectories": len(traces), "successes": sum(r["task_success"] for r in outcomes), "model_calls": 0}))


if __name__ == "__main__":
    main()
