"""Offline coverage for first-proposal publication on the v8 action path."""
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import for_family, group
from ..python_replay import prepare_suite
from ..python_replay.public_steps import extract_steps
from . import action_rules, l2_prompts, l2_refinement, prepare_event_suite, selection_policy, synthesize_skills
from . import synthesize_event_l2 as cli
from .test_replay import Model, finding, review


def archive(root, instance, histories):
    rows = [row for case, history in histories.items()
            for row in extract_steps("multi_select", instance, case, history)]
    buckets = group(rows)
    tasks = build_tasks(for_family(buckets, "multi_select"), instance)
    cards = [dict(bucket=t, skill=f"L1 hypothesis {t['id']}.") for t in tasks]
    args = SimpleNamespace(buckets=root / "buckets.json", l1_root=root / "L1", output=root / "out",
                           workers=2, gpu=0, max_reflections=0, no_replay=True)
    args.buckets.write_text(json.dumps(buckets))
    path = args.l1_root / instance / "skills.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(cards))
    inputs = SimpleNamespace(family="multi_select", pyramid_context="Use the current order.",
                             training=lambda _: list(histories), training_id=lambda case: case)
    return inputs, args


def pack(reward):
    return dict(action=dict(tool="pack", arguments=dict(item="c")), observation=dict(ok=True, reward=reward))


def gb_cases():
    return {
        "F": {"initial": {"order": {"birthday": False}, "box": []}, "step/1": pack(0)},
        "S": {"initial": {"order": {"birthday": True}, "box": []}, "step/1": pack(1),
              "step/2": dict(action=dict(tool="seal", arguments={}), observation=dict(ok=True)),
              "task_success": True},
    }


def ol_cases():
    def write(value):
        args = dict(section="f", fields={"access_slot": value})
        return dict(action=dict(tool="write_section", arguments=args), observation=dict(reward=0))
    return {slot: {"work_order": {"reference": {"access_slot": slot}},
                   "step/1": write("wrong"), "step/2": write(slot)}
            for slot in ("Monday", "Tuesday")}


def proposal(data):
    # A deliberately overbroad rule must reach the skill even when evidence disagrees.
    branch = dict(when="always", effect="Skip\nObserved reward 0.",
                  supporting_buckets=[data["buckets"][0]["bucket_id"]])
    return dict(rules=[dict(id="R1", event=data["action"], branches=[branch])], unresolved=[])


class SelectionTests(unittest.TestCase):
    def test_selection_plan_and_public_actions(self):
        projects = [("multi_select", p + "01") for p in ("GB", "MR", "OL", "PR")]
        with TemporaryDirectory() as tmp, patch.object(prepare_event_suite, "catalog", return_value=set(projects)):
            root = Path(tmp)
            prepare_suite.prepare(root / "inputs", instances=projects)
            default = prepare_event_suite.build_plan(root, "predict_cross")
            jobs = prepare_event_suite.build_plan(root, "predict_cross", selection_no_replay=True)
            for old, job in zip(default, jobs, strict=True):
                iid = job["instance"]
                if iid == "PR01":
                    self.assertEqual(job, old)
                    continue
                self.assertNotIn("no_replay", old)
                self.assertEqual(job["algorithm"], selection_policy.SELECTION_VERSION)
                self.assertTrue(job["no_replay"])
                self.assertIsNone(job["verification_protocol"])
                self.assertEqual((job["training_cases"], job["groups"]), (20, 8))
                receipt = job["l1_verification"]
                self.assertEqual((receipt["algorithm"], receipt["prediction_target"], receipt["max_rewrites"]),
                                 ("l1_bucket_prediction_cross_v2", "reward", 3))

    def test_only_current_selection_actions_use_v2(self):
        for iid, tool, version in (("PR01", "inspect", selection_policy.OPTION_VERSION),
                                   ("MR01", "set_device", selection_policy.OPTION_VERSION),
                                   ("OL01", "write_section", selection_policy.VERSION)):
            self.assertEqual(selection_policy.publication("multi_select", iid, tool=tool)[0], version)
        old = selection_policy.publication("multi_select", "OL01", tool="add_section",
                                           skill_schema="multi_select/OL/section-ids-v2/interactive")
        self.assertEqual(old[0], selection_policy.VERSION)
        check = selection_policy.condition_check([], {"case_outcomes": [{"case": "sample-alpha"}]})
        for condition in ("always", "not normally_remote", "first_order and gift_wrap", "training or large_meeting"):
            check(condition)
        for condition in ("R01/step/2", "OL01-002", "profile-18", "state_id == S1", "sample-alpha", "O2"):
            with self.subTest(condition=condition), self.assertRaises(action_rules.ExampleIdentifier):
                check(condition)

    def test_selection_repairs_only_flagged_conditions_and_merges_in_round_zero(self):
        for prefix, tool, arg, flag, final, detail in (
                ("GB", "pack", "item", "birthday", "seal", "valid first pack"),
                ("MR", "enable_device", "device", "presentation", "ready", "valid enable"),
                ("OL", "add_section", "section", "normally_remote", "submit", "valid first addition")):
            iid = prefix + "01"
            action = dict(tool=tool, arguments={arg: "c"})
            histories = {f"R{n:02d}": {
                "initial": {flag: bool(n % 2)},
                "step/1": dict(action=action, observation=dict(ok=True, reward=n % 2)),
                "step/2": dict(action=dict(tool=final, arguments={}), observation=dict(ok=True)),
                "task_success": bool(n % 2)} for n in (1, 2)}
            with self.subTest(instance=iid), TemporaryDirectory() as tmp:
                inputs, args = archive(Path(tmp), iid, histories)
                args.l1_check = "predict_cross"
                attempts = []
                saved = dict(when="not " + flag, effect="Skip\nObserved zero.", supporting_buckets=[iid + "-001"])

                def reply(data, meta):
                    if meta["phase"] == "l1_predict":
                        self.assertEqual(set(data), {"state", "action", "skill"})
                        return {"prediction": int(meta["record_id"].startswith("R01/"))}
                    if meta["phase"] == "l1_cross_review":
                        return dict(verdict="no_counterexample", claim="Scoped claim.", reason="Outside scope.")
                    self.assertEqual((meta["phase"], meta["round"]), ("propose", 0))
                    attempts.append(data)
                    self.assertEqual(data["action"], action)
                    self.assertEqual(len(data["case_outcomes"]), 2)
                    self.assertNotIn("operation_receipts", data)
                    if len(attempts) == 1:
                        first = dict(when="R01", effect="Include\nObserved one.", supporting_buckets=[iid + "-002"])
                        other = dict(first, when=iid + "-001", supporting_buckets=[iid + "-001", iid + "-002"])
                        rule = dict(id="R1", event=action, branches=[first, saved, other])
                        return dict(rules=[rule], unresolved=["Check later."])
                    self.assertEqual(data["branches"]["branch_2"], saved)
                    if len(attempts) == 2:
                        self.assertEqual(data["editable_fields"], {"branch_1": ["when"], "branch_3": ["when"]})
                        return {"branch_1": {"when": flag}, "branch_3": {"when": "S1"}}
                    self.assertEqual(data["editable_fields"], {"branch_3": ["when"]})
                    return {"branch_3": {"when": " " + flag + " "}}

                with patch.object(l2_refinement.baseline, "request", wraps=l2_refinement.baseline.request) as calls:
                    cli.run_instance(inputs, iid, args, lambda _: Model(reply))
                prompt, = [c.args[2][-1]["content"] for c in calls.call_args_list if c.args[5]["phase"] == "propose"]
                self.assertIn(action_rules.SELECTION_PROPOSAL, prompt)
                self.assertIn("including absent options", prompt)
                self.assertIn(detail, prompt)
                self.assertIn(selection_policy.CONDITIONS, prompt)
                self.assertEqual(len(attempts), 3)
                root = args.output / "L2/multi_select" / iid
                manifest = cli.read(root / "manifest.json")
                self.assertFalse(manifest["replay"])
                self.assertEqual(manifest["algorithm"], selection_policy.SELECTION_VERSION)
                self.assertEqual(manifest["l1_verification"]["prediction_target"], "reward")
                selection, = manifest["selections"]
                self.assertEqual(selection["selected_round"], 0)
                result = cli.read(root / selection["directory"] / selection["policy_source"])["value"]
                self.assertEqual(result["unresolved"], ["Check later."])
                self.assertEqual(result["rules"][0]["branches"], [
                    dict(when=flag, effect="Include\nObserved one.", supporting_buckets=[iid + "-002", iid + "-001"]),
                    saved])
                text = (root / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn(("ON if " if prefix == "MR" else "Include if ") + flag, text)
                self.assertFalse(list(root.rglob("round-1")))
                cli.run_instance(inputs, iid, args, lambda _: Model(self.fail))

    def test_selection_rejects_conflicts_and_out_of_scope_repairs(self):
        for conflict in (False, True):
            with self.subTest(conflict=conflict), TemporaryDirectory() as tmp:
                inputs, args = archive(Path(tmp), "GB01", gb_cases())
                args.verify_l1 = "off"
                attempts = []

                def reply(data, meta):
                    self.assertEqual((meta["phase"], meta["round"]), ("propose", 0))
                    attempts.append(data)
                    if "editable_fields" in data:
                        return {"branch_1": {"when": "always", "effect": "Include"}}
                    draft = proposal(data)
                    branches = draft["rules"][0]["branches"]
                    if conflict:
                        branches.append(dict(branches[0], effect="Include"))
                    else:
                        branches[0]["when"] = "case_id == R01"
                    return draft

                with self.assertRaises(l2_refinement.baseline.InvalidCandidate):
                    cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
                self.assertEqual(len(attempts), 3)
                self.assertFalse(list((args.output / "L2").rglob("SKILL.md")))

    def test_structured_histories_preserve_selection_evidence(self):
        from skill_experiments.family_inputs import FamilyInputs
        from ..python_replay.l2_refinement import prepare
        from ..python_replay.python_triples import project_inputs
        from .event_family import partition_actions

        for family in ("MR", "OL"):
            for number in range(1, 13):
                instance = f"{family}{number:02d}"
                with self.subTest(instance=instance):
                    inputs = FamilyInputs("multi_select", instance)
                    steps = {f"{h['id']}/step/{n}": step for h in inputs.histories
                             for n, step in enumerate(h["steps"], 1)
                             if step["action"]["tool"] not in ("ready", "submit")}
                    data = group(project_inputs(inputs, instance))
                    rows = [dict(bucket=t, skill="Test hypothesis") for t in build_tasks(data, instance)]
                    cards, evidence, records = prepare(rows, data, instance)
                    groups = partition_actions(cards, records, selection=True)
                    self.assertEqual(len(groups), 8)
                    self.assertCountEqual([r["record_id"] for g in groups for r in g.records], steps.keys())
                    for r in records:
                        step = steps[r["record_id"]]
                        source = r["source"]
                        self.assertFalse(source["unmapped_paths"])
                        self.assertEqual(source["event"], step["action"])
                        self.assertEqual(source["feedback"]["points"], step["points"])
                        self.assertEqual(source["feedback"]["reward"], step["observation"]["reward"])
                    self.assertCountEqual(
                        [(r["case"], r["feedback"]["terminal.outcome"]) for r in evidence["case_outcomes"]],
                        [(h["id"], h["outcome"]) for h in inputs.histories])

    def test_mr_v2_enables_share_one_device_rule(self):
        event = dict(tool="enable_device", arguments=dict(device="c"))
        histories = {
            name: {"booking": {"presentation": bool(value)}, "initial_on": [],
                   "step/1": dict(action=event, observation=dict(ok=True, on=["c"], reward=value)),
                   "step/2": dict(action=dict(tool="ready", arguments={}), observation=dict(ok=True, on=["c"])),
                   "task_success": bool(value)}
            for name, value in (("A", 1), ("B", 0))}
        with TemporaryDirectory() as tmp:
            inputs, args = archive(Path(tmp), "MR01", histories)
            args.verify_l1 = "off"

            def respond(data, meta):
                self.assertEqual(meta["phase"], "propose")
                self.assertEqual(data["action"], event)
                self.assertEqual(len(data["buckets"]), 2)
                self.assertEqual(len(data["case_outcomes"]), 2)
                return proposal(data)

            cli.run_instance(inputs, "MR01", args, lambda _: Model(respond))
            text = (args.output / "L2/multi_select/MR01/SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(text.count("**c**"), 1)
            self.assertIn("Always OFF", text)

    def test_section_id_actions_share_one_selection_rule(self):
        event = dict(tool="add_section", arguments=dict(section="f"))
        histories = {
            name: {"work_order": {"flags": {"normally_remote": bool(value)}},
                   "step/1": dict(action=event, observation=dict(ok=True, reward=value)),
                   "step/2": dict(action=dict(tool="submit", arguments={}), observation=dict(ok=True)),
                   "final_draft": ["f"], "task_success": bool(value)}
            for name, value in (("A", 1), ("B", 0))}
        with TemporaryDirectory() as tmp:
            inputs, args = archive(Path(tmp), "OL01", histories)
            args.verify_l1 = "off"

            def respond(data, meta):
                self.assertEqual(meta["phase"], "propose")
                self.assertEqual(data["action"], event)
                self.assertEqual(len(data["buckets"]), 2)
                self.assertEqual(len(data["case_outcomes"]), 2)
                return proposal(data)

            cli.run_instance(inputs, "OL01", args, lambda _: Model(respond))
            text = (args.output / "L2/multi_select/OL01/SKILL.md").read_text(encoding="utf-8")
            self.assertEqual(text.count("**f**"), 1)
            self.assertNotIn("reference", text)

    def test_original_group_inputs_and_schema_are_identical(self):
        for instance, histories in [("GB01", gb_cases()), ("OL01", ol_cases())]:
            with self.subTest(instance=instance), TemporaryDirectory() as tmp:
                inputs, args = archive(Path(tmp), instance, histories)
                args.verify_l1 = "off"  # Compare the original L2 prompts with identical unchecked cards.
                captured = {}
                calls = []

                class Writer(Model):
                    def generate(self, prompt, budget, metadata, *, response_format):
                        calls.append(metadata["phase"])
                        if metadata["phase"] == "propose":
                            data = json.loads(prompt[-1]["content"].rsplit("\n\n", 1)[1])
                            captured[data["event_family"]] = (prompt, response_format)
                        return super().generate(prompt, budget, metadata)

                def reply(data, meta):
                    if meta["phase"] == "verification":
                        return dict(finding(data, "support"), branch=1)
                    return proposal(data)

                args.no_replay = False
                cli.run_instance(inputs, instance, args, lambda _: Writer(reply))
                original = cli.read(args.output / "L2/multi_select" / instance / "manifest.json")
                self.assertIn("verification", calls)
                old = captured.copy()
                captured.clear()
                calls.clear()
                args.no_replay = True
                with self.assertRaisesRegex(ValueError, "fresh output"):
                    cli.run_instance(inputs, instance, args, lambda _: Writer(reply))
                args.output = Path(tmp) / "new"
                with patch.object(l2_refinement, "verify", side_effect=AssertionError), \
                        patch.object(action_rules, "operational_policy", side_effect=AssertionError):
                    cli.run_instance(inputs, instance, args, lambda _: Writer(reply))
                    cli.run_instance(inputs, instance, args, lambda _: Writer(self.fail))

                folder = args.output / "L2/multi_select" / instance
                manifest = cli.read(folder / "manifest.json")
                self.assertEqual(manifest["groups"], original["groups"])
                self.assertFalse(manifest["replay"])
                self.assertIn("l2_context_sha256", manifest)
                with patch.object(l2_prompts, "SYSTEM", "Changed L2 instructions."):
                    with self.assertRaisesRegex(ValueError, "fresh output"):
                        cli.run_instance(inputs, instance, args, lambda _: Writer(self.fail))
                self.assertEqual(manifest["algorithm"], selection_policy.SELECTION_VERSION if instance == "GB01"
                                 else selection_policy.VERSION)
                self.assertEqual(set(captured), set(old))
                self.assertEqual(calls, ["propose"] * len(old))
                for key, (prompt, schema) in captured.items():
                    first, old_schema = old[key]
                    self.assertEqual(schema, old_schema)
                    self.assertEqual(prompt[0]["content"], l2_prompts.SYSTEM)
                    self.assertNotEqual(prompt[0], first[0])
                    prefix = l2_prompts.reference(inputs.family, inputs.pyramid_context) + "\n\n"
                    self.assertTrue(prompt[1]["content"].startswith(prefix))
                    self.assertNotIn(prefix, first[1]["content"])
                    added = "\n\n" + selection_policy.INSTRUCTION
                    if instance == "GB01":
                        added += "\n" + selection_policy.CONDITIONS
                    added += "\nDescribe any remaining uncertainty in unresolved."
                    self.assertEqual(prompt[1]["content"].removeprefix(prefix).replace(added, ""),
                                     first[1]["content"])
                for g in manifest["groups"]:
                    current = folder / g["directory"]
                    data = json.loads(captured[g["event_family"]][0][-1]["content"].rsplit("\n\n", 1)[1])
                    self.assertEqual(cli.read(current / "round-0/candidate/result.json")["value"], proposal(data))
                    self.assertEqual(cli.read(current / "cost.json")["logical_pairs"], 0)
                    self.assertTrue(all(b["skill"].startswith("L1 hypothesis") for b in data["buckets"]))
                for name in ("verification.json", "withheld-branches.json", "operational-policy.json",
                             "audit.json", "round-1", "replay"):
                    self.assertFalse(list(folder.rglob(name)))
                text = (folder / "SKILL_LIBRARY.md").read_text(encoding="utf-8")
                self.assertEqual(text, (folder / "SKILL.md").read_text(encoding="utf-8"))
                self.assertNotIn("Unknown", text)
                if instance == "GB01":
                    self.assertEqual(len(captured), 1)
                    self.assertEqual(len(data["buckets"]), 2)
                    self.assertEqual(len(data["pre_action_states"]), 2)
                    self.assertIn("case_outcomes", data)
                    self.assertIn("**c** — Always skip.", text)
                else:
                    self.assertEqual(len(captured), 2)
                    self.assertEqual(text.count("**f**"), 2)
                    self.assertIn('access_slot = "wrong"', text)
                    self.assertIn("copy access_slot from reference", text)

    def test_compact_render_keeps_all_decisions_and_unresolved_cases(self):
        event = dict(tool="pack", arguments=dict(item="c"))
        branches = [dict(when="birthday", effect="Include\nc earned 1."),
                    dict(when="NOT birthday", effect="Skip\nc earned 0."),
                    dict(when="gift", effect="Ask for the recipient.")]
        rule = dict(event=event, branches=branches)
        text = selection_policy.render(dict(rules=[rule], unresolved=["No gift examples."]))
        self.assertIn("Include if birthday. Skip if NOT birthday.", text)
        self.assertIn("When gift, Ask for the recipient.", text)
        self.assertIn("No gift examples.", text)
        self.assertNotIn("earned", text)

    def test_conflicting_l1_rejections_and_duplicates_remain_in_one_request(self):
        histories = gb_cases()
        failed = histories["F"]
        failed["step/2"] = pack(0)
        failed["step/2"]["observation"]["ok"] = False
        failed["step/3"] = pack(0)
        with TemporaryDirectory() as tmp:
            inputs, args = archive(Path(tmp), "GB01", histories)
            args.verify_l1 = "off"  # Exercise the legacy L2 input with deliberately inconsistent cards.
            path = args.l1_root / "GB01/skills.json"
            cards = cli.read(path)
            cards[0]["skill"] = "Always include c."
            cards[1]["skill"] = "Never include c."
            path.write_text(json.dumps(cards))
            payloads = []

            def reply(data, meta):
                payloads.append(data)
                return proposal(data)

            cli.run_instance(inputs, "GB01", args, lambda _: Model(reply))
            data, = payloads
            claims = {b["skill"] for b in data["buckets"]}
            self.assertTrue({"Always include c.", "Never include c."} <= claims)
            self.assertEqual(sum(sum(b["state_counts"].values()) for b in data["buckets"]), 4)

    def test_unresolved_action_never_gets_a_fabricated_decision(self):
        rule = dict(event=pack(0)["action"], branches=[])
        text = selection_policy.render(dict(rules=[rule], unresolved=["Conflicting examples."]))
        self.assertEqual(text.strip(), "- **c** — Unresolved — Conflicting examples.")

    def test_preserve_qualifiers_when_the_writer_uses_free_text(self):
        branch = dict(when="always", effect="Include c (except for urgent orders).")
        rule = dict(event=pack(1)["action"], branches=[branch])
        text = selection_policy.render(dict(rules=[rule], unresolved=[]))
        self.assertIn(branch["effect"], text)

    def test_other_families_cannot_enter_the_compact_path(self):
        inputs = SimpleNamespace(family="multi_select")
        args = SimpleNamespace(no_replay=True, max_reflections=0)
        with self.assertRaisesRegex(ValueError, "GB/OL"):
            cli.run_instance(inputs, "ZZ01", args, self.fail)

    def test_cli_no_replay_uses_normal_training_inputs(self):
        with TemporaryDirectory() as tmp:
            inputs, args = archive(Path(tmp), "GB01", gb_cases())
            loader = Mock(return_value=inputs)
            module = SimpleNamespace(FamilyInputs=loader, FAMILIES={"multi_select": ("GB", "OL")})
            argv = ["writer", "GB01", "--no-replay", "--family", "multi_select", "--gpu", "0",
                    "--port", "19210", "--output", str(args.output), "--buckets", str(args.buckets),
                    "--l1-root", str(args.l1_root)]
            with patch.dict("sys.modules", {"skill_experiments.family_inputs": module}), \
                    patch.object(synthesize_skills, "model_factory", return_value=lambda _: Model(
                        lambda data, meta: review(data) if meta["phase"] == "l1_review" else proposal(data))), \
                    patch("sys.argv", argv):
                self.assertEqual(cli.main(runner=cli.run_instance, allow_no_replay=True), 0)
            loader.assert_called_once_with("multi_select", "GB01")
            self.assertTrue((args.output / "L2/multi_select/GB01/SKILL.md").exists())
            self.assertEqual(cli.read(args.output / "L2/multi_select/GB01/manifest.json")
                             ["l1_verification"]["passed"], 2)
            with patch("sys.argv", argv + ["--max-reflections", "1"]), patch("sys.stderr", io.StringIO()), \
                    self.assertRaises(SystemExit):
                cli.main(runner=cli.run_instance, allow_no_replay=True)

    def test_split_guard_and_changed_l1(self):
        with TemporaryDirectory() as tmp:
            inputs, args = archive(Path(tmp), "GB01", gb_cases())
            cli.run_instance(inputs, "GB01", args, lambda _: Model(
                lambda data, meta: review(data) if meta["phase"] == "l1_review" else proposal(data)))
            path = args.l1_root / "GB01/skills.json"
            cards = cli.read(path)
            cards[0]["skill"] = "New L1 claim."
            path.write_text(json.dumps(cards))
            with self.assertRaisesRegex(ValueError, "fresh output"):
                cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))
            inputs.training = lambda _: []
            with self.assertRaisesRegex(ValueError, "training cases"):
                cli.run_instance(inputs, "GB01", args, lambda _: Model(self.fail))
