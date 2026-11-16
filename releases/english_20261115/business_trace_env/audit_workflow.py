"""Offline workflow-conflict, unit-reward and frozen-test audit."""
import argparse
import copy
import json
import os
import random
import subprocess
import sys
from pathlib import Path

from .audit import check_relations, ids, sql_gold
from .build_fixture import save
from .build_workflow_fixture import replay, workflow_matrix
from .core import Session, answer_fields, public_event, resolve
from .reference import execute
from .scoring import WORKFLOW_ACTIONS, WORKFLOW_SCHEME
from .serve import DEFAULT_DATA, load_session, read, training_tasks


def complete(session):
    return session.success is True and session.scorer.reached == set(WORKFLOW_ACTIONS)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--source", type=Path, help="optional frozen v3 data to verify unchanged tests")
    args = parser.parse_args()
    data = args.data.resolve()
    config = read(data / "manifest.json")
    assert config["version"] == "BR01_v4" and config["progress_scheme"] == WORKFLOW_SCHEME
    worlds = read(data / "private/worlds.json")
    frozen_worlds = copy.deepcopy(worlds)
    tasks = training_tasks(data)
    traces = [json.loads(s) for s in (data / "public/training/trajectories.jsonl").read_text(encoding="utf-8").splitlines()]
    notes = read(data / "private/annotations.json")
    answers = read(data / "private/answers.json")
    questions = [json.loads(s) for s in (data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(traces) == 20 and len(questions) == 12
    for w in worlds.values():
        check_relations(w)
    all_tasks = {**tasks, **{q["id"]: q["task"] for q in questions}}
    for ident, task in all_tasks.items():
        assert sql_gold(worlds[ident], task) == answer_fields(resolve(worlds[ident], task)) == answer_fields(answers[ident])
    branches = 0
    for t in traces:
        ident = t["task_id"]
        s = replay(worlds[ident], tasks[ident], [e["action"] for e in t["steps"]])
        assert s.events == t["steps"] and s.done and t["task"] == tasks[ident]
        assert s.scorer.reached == {label for e in s.author_events for label in e["new_milestones"]}
        assert t["final"] == {"task_success": s.success, "workflow_success": complete(s),
            "points": len(s.scorer.reached), "progress": round(len(s.scorer.reached) / 7, 6),
            "termination_reason": s.termination_reason}
        assert all(e["reward"] in (0, 1) and e["progress"] == round(e["cumulative_reward"] / 7, 6) for e in s.events)
        assert sum(e["reward"] for e in s.events) == len(s.scorer.reached)
        if not s.success and s.termination_reason != "submitted":
            assert len(s.events) == 32 and all(e["reward"] == 0 for e in s.events[5:])
        for branch in notes[t["id"]]["branches"]:
            indices = set(branch["source_steps"])
            assert all(s.events[i-1]["reward"] == 0 for i in indices)
            reduced = replay(worlds[ident], tasks[ident], [e["action"] for e in s.events if e["step"] not in indices])
            assert complete(reduced)
            branches += 1
    contrast = workflow_matrix(worlds, tasks)
    assert contrast == read(data / "private/WORKFLOW_CONTRAST.json")
    assert contrast["answer_compatible_jointly"] == ["shipment_duty"]
    by_id = {t["id"]: t for t in traces}
    assert "list_shipments" not in contrast["matrix"]["T1"]["default_duty"]["tools"]
    assert "list_order_lines" not in contrast["matrix"]["T1"]["default_duty"]["tools"]
    assert "list_assignments" not in contrast["matrix"]["T1"]["shipment_manager"]["tools"]
    assert by_id["T1-R02"]["final"]["task_success"] and not by_id["T1-R02"]["final"]["workflow_success"]
    assert by_id["T1-R02"]["final"]["points"] == 3
    assert by_id["T1-R03"]["final"]["points"] == 5
    assert all(len(by_id[k]["steps"]) == 32 for k in ("T2-R08", "T3-R08"))

    reference_paths, deletions = [], 0
    rng = random.Random(20261105)
    for q in questions:
        ident, task = q["id"], q["task"]
        world = worlds[ident]
        assert all(ids(worlds[key]).isdisjoint(ids(world)) for key in tasks)
        for broad in (False, True):
            s = execute(load_session(data, case=ident), broad=broad)
            assert complete(s) and [e["reward"] for e in s.events].count(1) == 7
            assert s.events[-1]["action"]["arguments"]["answer"] == sql_gold(world, task)
            assert all(not ({"reward", "progress", "task_success", "new_milestones"} & public_event(e).keys()) for e in s.events)
            reference_paths.append({"id": ident, "broad": broad, "calls": len(s.events), "points": 7})
        s = execute(load_session(data, case=ident))
        assert [e["reward"] for e in s.events] == [1]*7
        for omitted in range(7):
            reduced = load_session(data, case=ident)
            for index, event in enumerate(s.events):
                if index != omitted:
                    reduced.step(event["action"]["tool"], event["action"]["arguments"])
            assert not complete(reduced)
            deletions += 1
        shuffled = copy.deepcopy(world)
        for rows in shuffled["tables"].values():
            rng.shuffle(rows)
        assert complete(execute(Session(shuffled, task, 14, progress_scheme=WORKFLOW_SCHEME)))

    # A query executed before its prerequisites gets no retrospective reward.
    plain = by_id["T1-R01"]["steps"]
    first_mail = next(e for e in by_id["T1-R04"]["steps"] if e["action"]["tool"] == "get_person")
    assert first_mail["reward"] == 0
    s = load_session(data, training=True, case="T1")
    for e in plain[:-1]:
        action = e["action"]
        s.step(action["tool"], action["arguments"])
        assert s.step(action["tool"], action["arguments"])["reward"] == 0
    assert s.step("submit_answer", plain[-1]["action"]["arguments"])["reward"] == 1
    assert complete(s)
    guessed = load_session(data, case="Q01")
    assert guessed.step("submit_answer", {"answer": sql_gold(guessed.world, guessed.task)})["reward"] == 1
    assert guessed.success and not complete(guessed)

    s = execute(load_session(data, case="Q09"))
    payload = "".join(json.dumps(e["action"])+"\n" for e in s.events)
    env = os.environ.copy()
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    child = subprocess.run([sys.executable, "-B", "-m", "business_trace_env.serve", "--data", str(data), "--case", "Q09"],
        input=payload, cwd=Path(__file__).resolve().parent.parent, text=True, encoding="utf-8", capture_output=True, check=True, env=env)
    visible = [json.loads(s) for s in child.stdout.splitlines()]
    assert len(visible) == 8 and visible[-1]["done"]
    assert all(not ({"reward", "cumulative_reward", "progress", "task_success", "new_milestones"} & e.keys()) for e in visible)
    if args.source:
        for name in ("public/tools.json", "public/test/questions.jsonl"):
            assert (args.source / name).read_bytes() == (data / name).read_bytes()
        for name in ("private/worlds.json", "private/answers.json"):
            original = read(args.source / name)
            current = read(data / name)
            assert all(original[q["id"]] == current[q["id"]] for q in questions)
    assert worlds == frozen_worlds
    report = {"passed": True, "model_calls": 0, "training_replays": 20,
              "answer_correct": sum(t["final"]["task_success"] for t in traces),
              "workflow_complete": sum(t["final"]["workflow_success"] for t in traces),
              "wrong_submissions": sum(not t["final"]["task_success"] and t["final"]["termination_reason"] == "submitted" for t in traces),
              "budget_exhaustions": 2, "zero_reward_branches_deleted": branches,
              "one_point_per_key_action": True, "repeat_queries_zero": True, "no_retrospective_credit": True,
              "correct_answer_alone_not_full_workflow": True, "independent_sql_gold": True,
              "reference_paths": reference_paths, "key_action_deletion_checks": deletions,
              "row_shuffle_checks": 12, "jsonl_test_feedback_hidden": True,
              "workflow_policy_matrix": contrast, "test_content_same_as_source": bool(args.source)}
    save(data, "private/OFFLINE_AUDIT.json", report)
    print(json.dumps({k: v for k, v in report.items() if k not in {"reference_paths", "workflow_policy_matrix"}}))


if __name__ == "__main__":
    main()
