"""Regression tests for projection, bucket grouping and channel-aware replay."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest

from .bucket_skills import bucket_messages, build_tasks
from .effect_buckets import for_family, group, observed_effect
from .l2_refinement import assess_record, prepare, scoped_policy_schema, validate_policy, verify
from .public_steps import extract_steps
from .state_diff import diff
from .task_effects import bucket_signature
from jsonschema import Draft7Validator


def record(row):
    return {"source": row, "condition": row["condition"], "record_id": row["action_id"],
            "effect": observed_effect(row)}


def assess(row, prediction):
    rule = {"id": "r1", "result": {"fixed": prediction}}
    return assess_record(record(row), [rule], {"r1": {"applies": "yes", "reason": "Applicable"}}, {"r1": set()})


def project(family, iid, events):
    return list(extract_steps(family, iid, "case", events))


class PublicEffectsTests(unittest.TestCase):
    def test_complete_partial_null_and_escaped_paths(self):
        old = {"a/b": None, "x": {"old": False}, "~": 0}
        new = {"a/b": False, "x": {"new": None}, "~": 0}
        full = diff(old, new, before_complete=True, after_complete=True)
        partial = diff(old, new)
        self.assertEqual([(e["path"], e["op"]) for e in full], [
            ("/a~1b", "changed"), ("/x/new", "added"), ("/x/old", "removed"), ("/~0", "unchanged")])
        self.assertEqual([e["op"] for e in partial], ["changed", "missing_before", "missing_after", "unchanged"])
        self.assertEqual(diff({"temperature": 20}, {"temperature": 21})[0]["after"], 21)

    def test_set_and_sequence_order_and_duplicates(self):
        old, new = {"items": ["a", "b", "a"]}, {"items": ["b", "a"]}
        self.assertEqual(diff(old, new, types={"/items": "set"}), [{"path": "/items", "op": "unchanged"}])
        self.assertEqual([e["op"] for e in diff(old, new)], ["changed", "changed", "removed"])
        self.assertEqual(diff(["A"], [], types={"": "set"}), [{"path": "", "op": "removed", "before": "A"}])

    def test_missing_inventory_and_reward(self):
        row, = project("multi_select", "GB01", {"initial": {"box": ["A"]},
            "step/1": {"action": {"tool": "pack"}, "observation": {"reward": 1}}})
        self.assertEqual(row["state_diff"], [{"path": "/box", "op": "missing_after", "before": ["A"]}])
        result = assess(row, {"feedback": {"kind": "feedback", "value": {"reward": 1}}})
        self.assertEqual(result["verdict"], "support")
        self.assertEqual(result["channels"], {"state": "unknown", "observations": "unknown", "feedback": "support"})

    def test_gift_box_seal_success_failure_and_missing_feedback(self):
        for field, nested in (("task_success", True), ("terminal.task_success", False)):
            with self.subTest(field=field):
                rows = []
                for case, success in (("won", True), ("lost", False), ("unreported", None)):
                    events = {"step/1": {"action": {"tool": "pack"}, "reward": 0},
                              "step/2": {"action": {"tool": "seal"}, "reward": 0}}
                    if success is not None:
                        events.update({"outcome": {"task_success": success}} if nested else {"task_success": success})
                    rows.extend(extract_steps("multi_select", "GB09", case, events))

                data = group(rows)
                tasks = build_tasks(data, "GB09")
                pack, = tasks
                self.assertEqual(pack["event"]["tool"], "pack")
                self.assertEqual(len(pack["evidence"]), 3)
                self.assertEqual(pack["effect"]["feedback"]["value"], {"reward": 0})
                _, proposal, records = prepare([{"bucket": pack, "skill": "Packing evidence."}], data, "GB09")
                self.assertEqual(proposal["case_outcomes"], pack["case_outcomes"])
                feedback = {r["case"]: r["feedback"] for r in proposal["case_outcomes"]}
                for case, success in (("won", True), ("lost", False)):
                    self.assertEqual(feedback[case], {"reward": 0, "terminal.outcome": {"task_success": success}}
                                     if nested else {"reward": 0, field: success})
                self.assertEqual(feedback["unreported"], {"reward": 0})
                self.assertTrue(all(r["task_event"]["tool"] == "pack" and r["source"]["feedback"] == {"reward": 0}
                                    for r in records))

    def test_read_then_change_and_terminal_timing(self):
        def receipt(items):
            return {"observation": {"available_outputs": items}}
        rows = project("dependency", "W01", {"initial": {}, "step/1": {"action": {"name": "inspect"},
            "observation": receipt(["A"])}, "step/2": {"action": {"name": "process"},
            "observation": receipt([])}, "terminal": {"task_success": True}})
        self.assertFalse(rows[0]["state_diff"])
        self.assertEqual(rows[0]["observations"]["available_outputs"], ["A"])
        self.assertFalse(rows[0]["feedback"])
        self.assertEqual(rows[1]["state_diff"], [{"path": "/available_outputs", "op": "removed", "before": "A"}])
        self.assertEqual(rows[1]["feedback"]["terminal.terminal"], {"task_success": True})

    def test_relative_state_groups_and_scores_each_member(self):
        rows = []
        for case, box, budget in (("one", [], 8), ("two", ["b"], 4)):
            rows.extend(extract_steps("multi_select", "GB09", case, {
                "initial": {"box": box, "calls_left": budget},
                "step/1": {"action": {"tool": "pack", "arguments": {"item": "a"}},
                           "observation": {"box": box + ["a"], "calls_left": budget - 1, "reward": 1}}}))
        data = group(rows)
        task, = build_tasks(data, "GB09")
        _, _, records = prepare([{"bucket": task, "skill": "Pack the item."}], data, "GB09")
        effect = task["effect"]
        self.assertEqual(effect["state"]["changes"], [{"path": "/box", "op": "added", "after": "a"},
                                                      {"path": "/calls_left", "op": "delta", "value": -1}])
        wrong = {**effect, "state": {**effect["state"], "changes": effect["state"]["changes"][1:]}}
        for row in records:
            for prediction, verdict in ((effect, "support"), (wrong, "conflict"),
                                        ({"feedback": effect["feedback"]}, "unknown")):
                rule = {"id": "r", "result": {"fixed": prediction}}
                answer = {"r": {"applies": "yes", "reason": "Pack action."}}
                self.assertEqual(assess_record(row, [rule], answer, {"r": set()})["verdict"], verdict)

    def test_dependency_replay_checks_voided_candidate_on_submission(self):
        rows = project("dependency", "CU01", {"initial": {"candidate_voided": False},
            "step/1": {"action": {"name": "finish_work_order"},
                       "observation": {"observation": {"candidate_voided": True}}},
            "outcome": {"task_success": False}})
        data = group(rows)
        task, = build_tasks(data, "CU01")
        _, _, records = prepare([{"bucket": task, "skill": "The candidate was voided."}], data, "CU01")
        effect = task["effect"]
        self.assertEqual(effect["state"]["changes"], [
            {"path": "/candidate_voided", "op": "changed", "before": False, "after": True}])
        rule = {"id": "r", "result": {"fixed": {**effect, "state": {**effect["state"], "changes": []}}}}
        answer = {"r": {"applies": "yes", "reason": "Submission."}}
        self.assertEqual(assess_record(records[0], [rule], answer, {"r": set()})["channels"]["state"], "conflict")

    def test_dependency_bucket_uses_immediate_status_binding_and_actual_changes(self):
        def call(case, *, status="processing_completed", keep=False, cost=1, target=None, slot="left"):
            initial = {"work_order_id": case, "starting_stock": ["source_rows", case],
                       "resources": {"work_units": 5}}
            args = {"work_order_id": target or case, "slot": slot}
            after = ["mapped_rows", case] + (["source_rows"] if keep else [])
            return next(extract_steps("dependency", "R02", case, {
                "initial": initial,
                "step/1": {"action": {"name": "map_lines", "arguments": args}, "observation": {
                    "operation": {"status": status},
                    "observation": {"available_outputs": after, "work_units": 5 - cost}}},
                "terminal": {"task_success": case == "A"}}))

        rows = [call("A"), call("B"), call("C", status="candidate_void"), call("D", keep=True),
                call("E", cost=2), call("F", target="wrong"), call("G", slot="right")]
        tasks = build_tasks(group(rows), "R02")
        self.assertEqual(len(tasks), 6)
        shared, = [t for t in tasks if len(t["evidence"]) == 2]
        self.assertEqual([m["case"] for m in shared["evidence"]], ["A", "B"])
        self.assertEqual([m["feedback"]["terminal.terminal"]["task_success"]
                          for m in shared["evidence"]], [True, False])
        self.assertEqual(shared["effect"]["state"]["changes"], [
            {"path": "/available_outputs", "op": "removed", "before": "source_rows"},
            {"path": "/available_outputs", "op": "added", "after": "mapped_rows"},
            {"path": "/work_units", "op": "delta", "value": -1}])

    def test_dependency_regroup_old_triples_without_changing_archived_buckets(self):
        row, = project("dependency", "FP02", {"initial": {"work_order_id": "order"},
            "step/1": {"action": {"name": "build", "arguments": {"work_order_id": "order"}},
                       "observation": {"operation": {"status": "processing_completed"},
                                       "observation": {"available_outputs": ["input", "product"]}}}})
        row["condition"]["opening"]["initial"]["starting_stock"] = "The supplied drawing contains input."
        event, effect = bucket_signature(row, dependency_profile=None)
        self.assertIn("available_outputs_snapshot", effect["observations"]["value"])
        leaf = {"event": event, "members": [row], "count": 1}
        archive = {"schema": "task_effect_event_v5", "families": {"FP02": "dependency"},
                   "instances": {"FP02": {"buckets": [{"effect": effect, "event_buckets": [leaf]}]}}}
        new, = build_tasks(group([row]), "FP02")
        self.assertEqual(new["effect"]["state"]["changes"], [
            {"path": "/available_outputs", "op": "added", "after": "product"}])
        old, = build_tasks(archive, "FP02")
        self.assertEqual(old["effect"], effect)
        self.assertNotIn("available_outputs", row["condition"]["state"])

    def test_bucket_key_excludes_unchanged_values_and_preserves_members(self):
        rows = []
        for i, before in enumerate(("00", "01")):
            rows.extend(extract_steps("state_prediction", "P01", str(i), {
                "step/1": {"action": {"button": "A"}, "before": {"colors": before},
                           "after": {"colors": "1" + before[1]}}}))
        tasks = build_tasks(group(rows), "P01")
        self.assertEqual(len(tasks), 1)
        self.assertEqual(len(tasks[0]["evidence"]), 2)
        self.assertEqual(tasks[0]["effect"]["state"]["changes"][0]["path"], "/colors/0")

    def test_duplicate_instance_names_are_scoped(self):
        rows = [project(f, "R01", {"step/1": {"action": {"name": "run"}, "reward": 0}})[0]
                for f in ("dependency", "state_prediction")]
        data = group(rows)
        self.assertEqual(set(data["instances"]), {"dependency/R01", "state_prediction/R01"})
        for family in ("dependency", "state_prediction"):
            self.assertEqual(len(build_tasks(for_family(data, family), "R01")), 1)
        with self.assertRaisesRegex(ValueError, "Duplicate step"):
            group(rows + rows[:1])

    def test_visible_and_unobserved_channels_scored_independently(self):
        row, = project("multi_select", "GB01", {"initial": {"box": [], "calls_left": 2},
            "step/1": {"action": {"tool": "pack"}, "observation": {"box": ["A"], "reward": 1}}})
        prediction = observed_effect(row)
        prediction["state"]["changes"].append({"path": "/calls_left", "op": "changed", "before": 2, "after": 1})
        prediction["feedback"]["value"] = {"reward": 0}
        verdict = assess(row, prediction)
        self.assertEqual(verdict["channels"]["state"], "support")
        self.assertEqual(verdict["channels"]["feedback"], "conflict")
        self.assertEqual(verdict["verdict"], "conflict")

    def test_l1_prompt_includes_partial_and_missing_condition_counts(self):
        evidence = [{"condition": facts} for facts in (
            {"gift_wrap": True}, {"gift_wrap": True}, {"gift_wrap": False}, {})]
        bucket = {"event": {"tool": "pack"}, "effect": {"reward": 1}, "evidence": evidence}
        payload = json.loads(bucket_messages({}, bucket)[1]["content"].rsplit("\n\n", 1)[1])
        stats = payload["condition_statistics"]
        self.assertEqual(stats["members"], 4)
        field, = stats["fields"]
        self.assertEqual(field["field"], "gift_wrap")
        self.assertEqual(field["missing"], 1)
        self.assertEqual({v["value"]: v["count"] for v in field["values"]}, {True: 2, False: 1})

    def test_synthesis_entry_point_consumes_public_buckets(self):
        from .synthesize_skills import run_instance
        rows = project("state_prediction", "R01", {
            "step/1": {"key": "K1", "before": ["AB"], "after": ["AB", "BD"]}})
        data = group(rows)
        rule = {"id": "r", "when": "AB is present", "event": {"key": "K1"},
                "result": {"fixed": observed_effect(rows[0])}, "supporting_buckets": ["R01-001"],
                "contrast_buckets": [], "overrides": []}
        authored_skill = "At step 1, pressing K1 with AB present added BD."
        proposals = []
        class Model:
            settings = SimpleNamespace(extraction_tokens=2048)
            def generate(self, messages, budget, metadata, **options):
                phase = metadata["phase"]
                if phase == "bucket_skill":
                    value = {"skill": authored_skill}
                elif phase == "propose":
                    proposals.append(messages[-1]["content"])
                    value = {"rules": [rule], "unresolved": []}
                else:
                    value = {"r1": {"applies": "yes", "reason": "AB is present."}}
                return SimpleNamespace(skill=lambda: json.dumps(value))
        with TemporaryDirectory() as folder:
            root = Path(folder)
            buckets = root / "buckets.json"
            buckets.write_text(json.dumps(data), encoding="utf-8")
            args = SimpleNamespace(buckets=buckets, output=root, l1_root=None, workers=1, gpu=0,
                                   max_reflections=0)
            inputs = SimpleNamespace(family="state_prediction", pyramid_context="Public rail task")
            run_instance(inputs, "R01", args, lambda path: Model())
            l1 = root / "L1" / "state_prediction" / "R01"
            row, = json.loads((l1 / "skills.json").read_bytes())
            self.assertEqual(row["skill"], authored_skill)
            self.assertEqual(row, json.loads((l1 / "R01-001" / "skill.json").read_bytes()))
            self.assertIn(authored_skill, proposals[0])
            output = root / "L2" / "state_prediction" / "R01"
            self.assertTrue((output / "SKILL.md").is_file())
            report = json.loads((output / "round-0/verification.json").read_bytes())
            self.assertEqual(report["channel_counts"]["state"]["support"], 1)

    def test_task_effect_preserves_direction_but_excludes_clock(self):
        def board(case, before, after, clock):
            return next(extract_steps("state_prediction", "P01", case, {"step/1": {
                "before": {"colors": before, "remaining_clicks": clock}, "action": {"name": "click", "button": "D"},
                "after": {"colors": after, "remaining_clicks": clock - 1}}}))
        rows = [board("A", "10", "00", 2), board("B", "11", "01", 4), board("C", "01", "11", 2)]
        tasks = build_tasks(group(rows), "P01")
        self.assertEqual(sorted(len(t["evidence"]) for t in tasks), [1, 2])
        self.assertNotEqual(observed_effect(rows[0]), observed_effect(rows[1]))

    def test_tank_and_queue_transforms_are_replayable(self):
        cases = [("TK01", {"valve": "V1"}, [2, 4], [3, 3], [8, 5], [9, 4], [1, -1]),
                 ("Q01", {"key": "K1"}, ["A", "B"], ["B", "A"], ["C", "D"], ["D", "C"], [1, 0])]
        for iid, event, before, after, other_before, other_after, expected in cases:
            rows = [next(extract_steps("state_prediction", iid, str(i), {"step/1": {
                "before": b, "action": event, "after": a}}))
                for i, (b, a) in enumerate([(before, after), (other_before, other_after)])]
            data = group(rows)
            tasks = build_tasks(data, iid)
            self.assertEqual(len(tasks), 1)
            _, _, records = prepare([{"bucket": tasks[0], "skill": "Observed change."}], data, iid)
            effect = tasks[0]["effect"]
            self.assertEqual(effect["state"]["value"], expected)
            for prediction, verdict in [(effect, "support"), ({"state": {**effect["state"], "value": expected[::-1]}}, "conflict")]:
                rule = {"id": "r", "result": {"fixed": prediction}}
                answer = {"r": {"applies": "yes", "reason": "Applicable"}}
                self.assertEqual(assess_record(records[0], [rule], answer, {"r": set()})["verdict"], verdict)

    def test_pr_inspection_groups_by_check_and_reward_but_keeps_raw_receipts(self):
        rows = []
        for case, check, reward, finding, state in (
                ("A", "A", 1, "consistent", {}),
                ("B", "A", 1, "consistent", {"remaining_calls": 10}),
                ("C", "A", 1, "subject_identity_mismatch", {"remaining_calls": 10}),
                ("D", "A", 0, "consistent", {}),
                ("E", "B", 1, "consistent", {})):
            rows.extend(extract_steps("multi_select", "PR01", case, {
                "initial": {"application": {"application_id": case}, **state},
                "step/1": {"action": {"tool": "inspect", "arguments": {"application_id": case, "check_id": check}},
                           "observation": {"reward": reward, "remaining_calls": 9,
                                           "observation": {"finding": finding}}},
                "outcome": {"task_success": case == "A"}}))
        original = json.loads(json.dumps(rows))
        data = group(rows)
        tasks = build_tasks(data, "PR01")
        self.assertEqual(len(tasks), 3)
        by_key = {}
        for task in tasks:
            reward = task["effect"]["feedback"]["value"]["reward"]
            self.assertEqual(task["effect"], {"feedback": {"kind": "feedback", "value": {"reward": reward}}})
            by_key[task["event"]["arguments"]["check_id"], reward] = [m["case"] for m in task["evidence"]]
        self.assertEqual(by_key, {("A", 1): ["A", "B", "C"], ("A", 0): ["D"], ("B", 1): ["E"]})
        members = {m["case"]: m for task in tasks for m in task["evidence"]}
        for row in original:
            for key in ("observations", "state_diff", "event", "feedback"):
                self.assertEqual(members[row["case"]][key], row[key])
        self.assertEqual(rows, original)

    def test_receipts_and_report_arguments_are_scoped_to_the_case(self):
        def episode(case, ref, citation):
            return list(extract_steps("multi_select", "PR01", case, {
                "initial": {"application": {"application_id": case}},
                "step/1": {"action": {"tool": "inspect", "arguments": {"application_id": case, "check_id": "B"}},
                           "observation": {"observation": {"evidence_id": ref, "check_id": "B", "finding": "ok"}}},
                "step/2": {"action": {"tool": "submit_report", "arguments": {"application_id": case,
                           "report": {"decision": "approve", "checks": [{"check_id": "B", "evidence_id": citation}]}}}},
                "outcome": {"task_success": True}}))
        a, b, c = episode("A", "V1", "V1"), episode("B", "V9", "V9"), episode("C", "V1", "V8")
        self.assertEqual(bucket_signature(a[-1]), bucket_signature(b[-1]))
        self.assertNotEqual(bucket_signature(a[-1]), bucket_signature(c[-1]))
        data = group(a + b + c)
        tasks = build_tasks(data, "PR01")
        legacy = [{**r, "condition": {k: v for k, v in r["condition"].items() if k != "inspection_evidence"}}
                  for r in reversed(a + b + c)]
        self.assertEqual([(t["event"], t["effect"]) for t in tasks],
                         [(t["event"], t["effect"]) for t in build_tasks(group(legacy), "PR01")])
        _, _, records = prepare([{"bucket": t, "skill": "Evidence."} for t in tasks], data, "PR01")
        self.assertTrue(all(r["source"]["event"]["arguments"]["application_id"] == r["source"]["case"]
                            for r in records))
        self.assertTrue(all("application_id" not in r["task_event"].get("arguments", {}) for r in records))

    def test_replay_uses_task_event_and_keeps_raw_member_action(self):
        rows = []
        for case, contact in (("A", "Ann"), ("B", "Bob")):
            rows.extend(extract_steps("multi_select", "OL01", case, {
                "work_order": {"reference": {"contact": contact}},
                "step/1": {"action": {"tool": "write_section", "arguments": {
                    "section": "b", "fields": {"contact": contact}}}, "reward": 1}}))
        data = group(rows)
        tasks = build_tasks(data, "OL01")
        self.assertEqual(len(tasks), 1)
        cards, _, records = prepare([{"bucket": tasks[0], "skill": "Match the reference."}], data, "OL01")
        event = cards[0]["event"]
        self.assertEqual(event["arguments"]["fields"]["contact"], {"reference": "contact"})
        self.assertEqual([r["source"]["event"]["arguments"]["fields"]["contact"] for r in records], ["Ann", "Bob"])
        test = self
        class Judge:
            settings = SimpleNamespace(extraction_tokens=128)
            def generate(self, messages, *args, **kwargs):
                payload = json.loads(messages[-1]["content"].rsplit("\n\n", 1)[1])
                test.assertEqual(payload["event"], event)
                return SimpleNamespace(skill=lambda: '{"r1":{"applies":"yes","reason":"Matches."}}')
        rule = {"id": "r", "when": "Field matches reference", "event": event,
                "result": {"fixed": cards[0]["effect"]}, "overrides": []}
        with TemporaryDirectory() as folder:
            report = verify("", {"rules": [rule]}, records, lambda path: Judge(), Path(folder), "OL01", 1)
        self.assertEqual(report["counts"]["support"], 2)

    def test_label_replay_from_semantic_buckets_hides_submitted_label(self):
        rows = project("boolean", "MX01", {"input": {"text": "example"}, "submitted": "labelA",
                                            "feedback": {"correct": True}})
        data = group(rows)
        tasks = build_tasks(data, "MX01")
        cards, _, records = prepare([{"bucket": tasks[0], "skill": "Evidence"}], data, "MX01")
        policy = {"rules": [{"id": "r", "when": "Observed input", "result": {"choose": "labelA"},
                   "event": {"submitted": "*"}, "supporting_buckets": [tasks[0]["id"]],
                   "contrast_buckets": [], "overrides": []}], "unresolved": []}
        Draft7Validator(scoped_policy_schema(cards)).validate(policy)
        validate_policy(policy, cards)
        test = self
        class Judge:
            settings = SimpleNamespace(extraction_tokens=128)
            def generate(self, messages, *args, **kwargs):
                payload = json.loads(messages[-1]["content"].rsplit("\n\n", 1)[1])
                test.assertNotIn("event", payload)
                test.assertNotIn("labelA", json.dumps(payload))
                return SimpleNamespace(skill=lambda: '{"r1":{"applies":"yes","reason":"matches"}}')
        with TemporaryDirectory() as folder:
            report = verify("", policy, records, lambda path: Judge(), Path(folder), "MX01", 1)
        self.assertEqual(report["counts"]["support"], 1)
        self.assertEqual(report["channel_counts"]["state"]["unknown"], 1)
