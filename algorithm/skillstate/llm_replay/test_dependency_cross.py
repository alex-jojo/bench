"""Exercise dependency Predict Cross and first-proposal L2 without a model server."""
import json
import unittest
from collections import Counter
from functools import partial
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

from ..python_replay import dependency_evidence as evidence
from ..python_replay import l2_refinement as baseline
from ..python_replay import prepare_suite
from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import for_family, group
from ..python_replay.public_steps import extract_steps
from . import dependency_conditions, l1_cross, l1_prediction, selection_policy, synthesize_event_l2 as cli, synthesize_skills
from .prepare_event_suite import training_plan, validate_library
from . import action_rules, l2_prompts
from .test_event_l2 import action_rule
from .test_replay import Model


def history(order, action, stock, status, *, target="final"):
    ok = status in ("processing_completed", "publication_accepted")
    receipt = {"operation": {"status": status}, "work_order_ended": not ok}
    if status == "processing_completed":
        receipt["observation"] = {"available_outputs": ["input", "product"]}
    args = {"work_order_id": order}
    return {
        "initial": dict(work_order_id=order, required_output=target, starting_stock=stock),
        "step/1": dict(action=dict(name=action, arguments=args), observation=receipt, reward=int(not ok)),
        "terminal": {"task_success": False},
    }


class DependencyCross(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_prepare_dependency_inputs_from_public_training(self):
        from skill_experiments.family_inputs import FamilyInputs

        # A single outcome per action leaves no sibling records to review.
        instances = {"CU01": (15, 17), "FP01": (12, 0), "R01": (11, 40), "W01": (17, 54)}
        catalog = {("dependency", iid) for iid in instances} | {("state_prediction", "R01")}
        args = ["prepare_suite", str(self.root), "--family", "dependency"]
        with patch.object(prepare_suite, "catalog", return_value=catalog), patch("sys.argv", args):
            prepare_suite.main()
        self.assertFalse((self.root / "state_prediction").exists())
        for iid in instances:
            with self.subTest(instance=iid):
                path = self.root / "dependency" / f"{iid[:-2]}-buckets.json"
                data = for_family(cli.read(path), "dependency")
                self.assertEqual(set(data["instances"]), {iid})
                inputs = FamilyInputs("dependency", iid)
                ids = {inputs.training_id(row) for row in inputs.training(iid)}
                plan = training_plan(data, iid, ids, self.root / "unused", cross=True)
                self.assertEqual(plan["training_cases"], 20)
                self.assertGreater(plan["groups"], 0)
                self.assertEqual((plan["cards"], plan["cross_members"]), instances[iid])

    def test_fp02_footprints_share_one_effect_across_opening_and_later_calls(self):
        prepare_suite.prepare(self.root, instances=[("dependency", "FP02")])
        tasks = build_tasks(cli.read(self.root / "dependency/FP-buckets.json"), "FP02")
        task, = [t for t in tasks if t["event"]["name"] == "build_wall_footprints"]
        self.assertEqual(l1_cross.siblings(tasks)[task["id"]], [])
        self.assertEqual(task["effect"]["observations"]["value"], {"operation_status": "processing_completed"})
        self.assertEqual(task["effect"]["state"]["changes"], [
            {"path": "/available_outputs", "op": "added", "after": "wall_footprints"},
            {"path": "/remaining_calls", "op": "delta", "value": -1},
            {"path": "/work_units", "op": "delta", "value": -1}])
        members = {m["case"]: m for m in task["evidence"]}
        self.assertEqual(len(members), 11)
        opening, later = members["R17"], members["R08"]
        self.assertEqual((opening["action_id"], later["action_id"]), ("step/1", "step/4"))
        self.assertEqual(opening["refs"]["before"]["available_outputs"], "/initial/starting_stock")
        self.assertIn("door_positions", opening["condition"]["state"]["available_outputs"])
        self.assertNotIn("door_positions", later["condition"]["state"]["available_outputs"])
        self.assertNotEqual(opening["event"]["arguments"], later["event"]["arguments"])

    def writer(self, iid, histories, reply, *, extra=()):
        source = self.root / f"{iid}.json"
        data = group(row for case, h in histories.items() for row in extract_steps("dependency", iid, case, h))
        source.write_text(json.dumps(data))
        inputs = SimpleNamespace(family="dependency", pyramid_context="Public interface",
                                 training=lambda _: list(histories), training_id=str)
        module = SimpleNamespace(FamilyInputs=lambda *_: inputs,
                                 FAMILIES={"dependency": ("CU", "FP", "R", "W"), "state_prediction": ("R",)})
        out = self.root / "jobs" / "dependency" / iid / "output"
        argv = ["writer", iid, "--family", "dependency", "--buckets", str(source), "--output", str(out),
                "--l1-check", "predict_cross", "--no-replay", "--gpu", "0", "--port", "19210", *extra]
        with patch.dict("sys.modules", {"skill_experiments.family_inputs": module}), \
                patch.object(synthesize_skills, "model_factory", return_value=lambda _: Model(reply)), \
                patch("sys.argv", argv):
            self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
        return out

    def test_blind_processing_cross_rewrite_and_first_proposal(self):
        for iid, stock, empty in [
            ("CU01", "The supplied image already contains input. The supplier has performed no other listed installations.",
             "The supplied image has no ready component outputs. The supplier has performed no other listed installations."),
            ("FP01", "The supplied drawing contains input.", "The supplied drawing contains other."),
            ("R01", ["input"], []),
            ("W01", ["input"], []),
        ]:
            with self.subTest(iid=iid):
                histories = {
                    "pass": history("order-a", "process", stock, "processing_completed"),
                    "fail": history("order-b", "process", empty, "candidate_void"),
                }
                calls = Counter()

                def reply(data, meta):
                    phase = meta["phase"]
                    calls[phase] += 1
                    if phase == "bucket_skill":
                        self.assertIn("available_outputs", data["evidence"][0]["condition"]["state"])
                        self.assertIn("operation_status", data["evidence"][0]["immediate_effect"])
                        return {"skill": "Processing always completes."}
                    if phase in ("l1_predict", "l1_cross_review"):
                        self.assertNotIn("order-", json.dumps(data))
                        initial = data["state"]["opening"]["initial"]
                        self.assertEqual(data["action"]["arguments"]["work_order_id"], initial["work_order_id"])
                        has_input = "input" in data["state"]["state"]["available_outputs"]
                        status = "processing_completed" if has_input else "candidate_void"
                        if phase == "l1_predict":
                            self.assertEqual(set(data), {"skill", "action", "state"})
                            self.assertNotIn("operation_status", data)
                            self.assertNotIn("reward", data["state"])
                            return {"prediction": status if meta["round"] else "processing_completed"}
                        self.assertEqual(data["operation_status"], status)
                        self.assertNotIn("reward", data)
                        self.assertEqual(data.get("added"), ["product"] if has_input else None)
                        verdict = "counterexample" if not meta["round"] and not has_input else "no_counterexample"
                        return dict(verdict=verdict, claim="Processing completes.", reason="Checked the input.")
                    if phase == "l1_predict_rewrite":
                        self.assertEqual(len(data["in_bucket"]), 1)
                        if data["cross_feedback"]:
                            self.assertEqual(data["cross_feedback"][0]["operation_status"], "candidate_void")
                        return {"skill": "Processing completes with input."}
                    self.assertEqual((phase, meta["round"]), ("propose", 0))
                    self.assertEqual({b["skill"] for b in data["buckets"]}, {"Processing completes with input."})
                    self.assertNotIn("cross_reviews", data)
                    self.assertCountEqual([r["operation_status"] for r in data["operation_receipts"]],
                                          ["processing_completed", "candidate_void"])
                    by_status = {r["operation_status"]: r for r in data["inventory_counts"]}
                    self.assertEqual(by_status["processing_completed"]["present"], {"input": 1})
                    self.assertNotIn("input", by_status["candidate_void"]["present"])
                    for r in data["operation_receipts"]:
                        self.assertIn(r["state_id"], data["pre_action_states"])
                        self.assertEqual("input" in r["before_outputs"], r["operation_status"] == "processing_completed")
                    return dict(rules=[action_rule(data, "'input' in available_outputs")], unresolved=[])

                with patch.object(baseline, "request", wraps=baseline.request) as requests:
                    out = self.writer(iid, histories, reply)
                prompt, = [c.args[2] for c in requests.call_args_list if c.args[5]["phase"] == "propose"]
                self.assertEqual(prompt[0]["content"], l2_prompts.SYSTEM)
                self.assertIn("Public interface", prompt[-1]["content"])
                self.assertEqual(calls, dict(bucket_skill=2, l1_predict=4, l1_cross_review=4,
                                             l1_predict_rewrite=2, propose=1))
                self.assertEqual(cli.read(out / "L1/dependency" / iid / "manifest.json")["prompt_version"],
                                 "dependency_inventory_predict_v3")
                folder = out / "L2/dependency" / iid
                manifest = cli.read(folder / "manifest.json")
                self.assertEqual(manifest["algorithm"], selection_policy.DEPENDENCY_VERSION)
                self.assertIs(manifest["replay"], False)
                self.assertFalse(list(folder.rglob("verification.json")))
                self.assertIn("'input' in available_outputs", (folder / "SKILL.md").read_text(encoding="utf-8"))
                check = manifest["l1_verification"]
                self.assertEqual((check["prediction_target"], check["cross_members"]), ("operation_status", 2))
                self.assertEqual((check["passed_initially"], check["passed"], check["rewrites"]), (0, 2, 2))
                self.assertEqual(check["algorithm"], l1_cross.VERSION)

        job = dict(family="dependency", instance=iid, groups=1, cards=2, records=2, no_replay=True,
                   algorithm=selection_policy.DEPENDENCY_VERSION, verification_protocol=None,
                   l1_verification=dict(algorithm=l1_cross.VERSION, mode="predict_cross",
                                        prediction_target="operation_status", cross_members=2, max_rewrites=3))
        self.assertEqual(validate_library(folder, job), (folder / "SKILL.md").read_bytes())
        manifest["selections"][0]["selected_round"] = 1
        (folder / "manifest.json").write_text(json.dumps(manifest))
        with self.assertRaisesRegex(ValueError, "one v8 rule"):
            validate_library(folder, job)

    def test_repair_only_bad_conditions_then_merge_in_round_zero(self):
        good = "'input' in available_outputs"
        saved = dict(when="'input' not in available_outputs", effect="The candidate is void.",
                     supporting_buckets=["FP08-002"])
        requests = []

        def reply(data, meta):
            if meta["phase"] == "bucket_skill":
                return {"skill": "Processing completes with input."}
            if meta["phase"] == "l1_predict":
                return {"prediction": "processing_completed" if data["state"]["state"]["available_outputs"]
                        else "candidate_void"}
            if meta["phase"] == "l1_cross_review":
                return dict(verdict="no_counterexample", claim="Requires input.", reason="Consistent.")
            self.assertEqual((meta["phase"], meta["round"]), ("propose", 0))
            requests.append(data)
            if len(requests) == 1:
                rule = action_rule(data, "work_order_id == 'floor-plan-FP08-training-R02'")
                first, = rule["branches"]
                first["supporting_buckets"] = ["FP08-001"]
                rule["branches"].extend([saved, dict(first, when="bucket_id == 'FP08-002'",
                                                     supporting_buckets=["FP08-002"])])
                return dict(rules=[rule], unresolved=["The cost is unknown."])
            self.assertEqual(data["branches"]["branch_2"], saved)
            self.assertEqual(data["operation_receipts"], requests[0]["operation_receipts"])
            if len(requests) == 2:
                self.assertEqual(data["editable_fields"], {"branch_1": ["when"], "branch_3": ["when"]})
                return {"branch_1": {"when": good}, "branch_3": {"when": "state is S1"}}
            self.assertEqual(data["editable_fields"], {"branch_3": ["when"]})
            self.assertEqual(data["branches"]["branch_1"]["when"], good)
            return {"branch_3": {"when": good}}

        histories = {
            "R02": history("floor-plan-FP08-training-R02", "process", ["input"], "processing_completed"),
            "R01": history("floor-plan-FP08-training-R01", "process", [], "candidate_void"),
        }
        folder = self.writer("FP08", histories, reply) / "L2/dependency/FP08"
        self.assertEqual(len(requests), 3)
        self.assertFalse(list(folder.rglob("verification.json")))
        self.assertFalse(list(folder.rglob("round-1")))
        policy = cli.read(next(folder.glob("*/round-0/candidate/result.json")))["value"]
        self.assertEqual(policy["unresolved"], ["The cost is unknown."])
        self.assertEqual(policy["rules"][0]["branches"], [
            dict(when=good, effect="The recorded action succeeds.", supporting_buckets=["FP08-001", "FP08-002"]),
            saved])
        self.assertIn("evidence: FP08-001, FP08-002", (folder / "SKILL.md").read_text(encoding="utf-8"))

    def test_duplicate_branches_keep_evidence_and_reject_conflicts(self):
        cards = [dict(bucket_id=bid) for bid in ("B1", "B2", "B3")]
        event = {"name": "process"}
        schema = action_rules.policy_schema(event, cards)
        prepare = partial(dependency_conditions.prepare_branches, check=dependency_conditions.condition_check([], {}))
        validate = action_rules.validator(schema, prepare_branches=prepare)
        first = dict(when="Input present", effect="Produce output.", supporting_buckets=["B2", "B1"])
        other = dict(first, when="Alternative present")
        duplicate = dict(first, supporting_buckets=["B1", "B3", "B3"])
        rule = dict(id="R1", event=event, branches=[first, other, duplicate])
        draft = dict(rules=[rule], unresolved=[])
        result = validate(draft)
        self.assertEqual(result["rules"][0]["branches"],
                         [dict(first, supporting_buckets=["B2", "B1", "B3"]), other])
        self.assertEqual(validate(result), result)
        self.assertEqual(first["supporting_buckets"], ["B2", "B1"])
        with self.assertRaisesRegex(ValueError, "distinct"):
            action_rules.validator(schema)(draft)
        for change in [dict(effect="Void the candidate."), dict(effect="Produce output. Cite bucket B3."),
                       dict(supporting_buckets=["unknown"]), dict(when=" "), dict(effect=" ")]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                validate(dict(draft, rules=[dict(rule, branches=[first, dict(duplicate, **change)])]))

    def test_repair_rejects_out_of_scope_edits_and_stops_after_three_attempts(self):
        cards = [dict(bucket_id="B1")]
        schema = action_rules.policy_schema({"name": "process"}, cards)
        check = dependency_conditions.condition_check([], {"pre_action_states": {"S1": {}}})
        validate = action_rules.validator(schema, prepare_branches=partial(dependency_conditions.prepare_branches,
                                                                          check=check))
        draft = action_rule(dict(action={"name": "process"}, buckets=cards), "S1")
        attempts = []

        def reply(data, meta):
            attempts.append(data)
            if len(attempts) == 1:
                return dict(rules=[draft], unresolved=[])
            if len(attempts) == 2:
                return {"branch_1": dict(when="Input present", effect="Unrelated effect.")}
            return {"branch_1": dict(when="Input present"), "branch_2": dict(when="Always")}

        with self.assertRaises(baseline.InvalidCandidate):
            baseline.request(lambda _: Model(reply), self.root, baseline.messages("Context", "Propose", {}),
                             schema, validate, {"phase": "propose"}, candidate_cards=cards,
                             field_repair=partial(dependency_conditions.repair_conditions, "Context", {}))
        self.assertEqual(len(attempts), 3)
        self.assertFalse((self.root / "result.json").exists())

    def test_workshop_submission_targets_and_excluded_handoff(self):
        cases = {
            "a": history("a", "finish_work_order", ["x"], "publication_accepted", target="product-one"),
            "b": history("b", "finish_work_order", [], "publication_rejected", target="product-one"),
            "c": history("c", "finish_work_order", ["x"], "publication_accepted", target="output:x"),
            "d": history("d", "deliver", ["x"], "publication_accepted", target="delivered"),
        }
        for key, h in cases.items():
            h["terminal"]["task_success"] = key != "b"
        seen = []

        def reply(data, meta):
            if meta["phase"] == "bucket_skill":
                return {"skill": "Submit when x is present."}
            if meta["phase"] == "l1_cross_review":
                self.assertEqual(data["action"]["name"], "finish_work_order")
                self.assertEqual(data["state"]["opening"]["initial"]["required_output"], "product-one")
                self.assertIn(data["operation_status"], ("publication_accepted", "publication_rejected"))
                return dict(verdict="no_counterexample", claim="Submit with x.", reason="The condition agrees.")
            self.assertEqual(meta["phase"], "l1_predict")
            seen.append(data["state"]["opening"]["initial"]["required_output"])
            return {"prediction": "publication_accepted" if data["state"]["state"]["available_outputs"]
                    else "publication_rejected"}

        out = self.writer("W01", cases, reply, extra=("--verify-l1-only",))
        check = cli.read(out / "L1-verified/dependency/W01/manifest.json")
        self.assertEqual((check["members"], check["prediction_counts"]["consistent"]), (3, 3))
        self.assertEqual((check["cross_members"], len(check["without_cross_evidence"])), (2, 1))
        self.assertCountEqual(seen, ["product-one", "product-one", "delivered"])
        self.assertFalse((out / "L2").exists())

    def test_unknown_inventory_and_missing_receipt_do_not_become_failures(self):
        h = history("order", "process", "Partial list includes input.", "processing_completed")
        row, = extract_steps("dependency", "CU01", "A", h)
        self.assertIsNone(evidence.inventory(row))
        self.assertNotIn("added", evidence.receipt(row))
        counts, = dependency_conditions.inventory_counts([
            dict(before_outputs=None, operation_status="processing_completed"),
            dict(before_outputs=["input"], operation_status="processing_completed")])
        self.assertEqual((counts["calls"], counts["unknown"], counts["present"]), (2, 1, {"input": 1}))
        row["condition"]["opening"]["initial"]["starting_stock"] = ["x"]
        row["action_id"] = "step/2"
        self.assertIsNone(evidence.inventory(row))
        row["observations"] = {}
        with self.assertRaisesRegex(ValueError, "operation.status"):
            evidence.operation_status(row)
        self.assertEqual(l1_prediction.profile("state_prediction", "R01")[0], "tracks")
        self.assertEqual(selection_policy.publication("state_prediction", "R01")[0],
                         selection_policy.STATE_VERSION)
        self.assertNotEqual(selection_policy.publication("dependency", "R01")[0],
                            selection_policy.STATE_VERSION)

    def test_no_sibling_rewrite_preserves_unknown_stock_and_current_order_binding(self):
        h = history("private-order", "process", "Unspecified stock.", "processing_completed")
        h["step/1"]["action"]["arguments"].update(work_order_id="wrong-order", slot="left")

        def reply(data, meta):
            if meta["phase"] == "bucket_skill":
                return {"skill": "Observed processing."}
            if meta["phase"] == "l1_predict_rewrite":
                self.assertEqual(data["cross_feedback"], [])
                own, = data["in_bucket"]
                self.assertEqual(own["expected"], "processing_completed")
                self.assertIn("after_snapshot", own)
                self.assertNotIn("added", own)
                return {"skill": "Keep the processing outcome scoped to this stock."}
            self.assertEqual(meta["phase"], "l1_predict")
            self.assertNotIn("available_outputs", data["state"]["state"])
            self.assertNotIn("after_snapshot", data)
            self.assertEqual(data["action"]["arguments"], {"work_order_id": "<other>", "slot": "left"})
            return {"prediction": "processing_completed" if meta["round"] else None}

        out = self.writer("CU01", {"a": h}, reply, extra=("--verify-l1-only", "--l1-rewrites", "1"))
        check = cli.read(out / "L1-verified/dependency/CU01/manifest.json")
        self.assertEqual((check["rewrites"], check["passed"], check["cross_members"]), (1, 1, 0))

    def test_publication_counts_keep_distinct_products_and_unknowns_separate(self):
        calls = [
            dict(operation_status="publication_accepted", required_output=target, before_outputs=stock)
            for target, stock in [("alpha", ["x"]), ("alpha", None), ("beta", ["y"])]]
        counts = {row["required_output"]: row for row in dependency_conditions.inventory_counts(calls)}
        self.assertEqual(counts["alpha"]["present"], {"x": 1})
        self.assertEqual(counts["alpha"]["unknown"], 1)
        self.assertEqual(counts["beta"]["present"], {"y": 1})
