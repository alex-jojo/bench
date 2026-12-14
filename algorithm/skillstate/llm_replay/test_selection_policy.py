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
from ..python_replay.public_steps import extract_steps
from . import action_rules, l2_refinement, selection_policy, synthesize_skills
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
                self.assertEqual(set(captured), set(old))
                self.assertEqual(calls, ["propose"] * len(old))
                for key, (prompt, schema) in captured.items():
                    first, old_schema = old[key]
                    self.assertEqual(schema, old_schema)
                    self.assertEqual(prompt[0], first[0])
                    self.assertIn("may conflict", prompt[1]["content"])
                    self.assertEqual(prompt[1]["content"].replace("\n\n" + selection_policy.INSTRUCTION, ""),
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
