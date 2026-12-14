"""Check that live induction entry points use the common scope and the selected instance's evidence."""
import json
from pathlib import Path
import unittest

import multi_select
from component_upgrade_env import install_dataset
from experiments.four_systems.experiment import Env as Interactive
from experiments.selection.experiment import Env as Selection
from skill_experiments.bool_skills import evidence
from skill_experiments.family_inputs import FamilyInputs
from skill_experiments.induction_prompts import POOLED, SINGLE
from skill_experiments.workflow_suite_adapter import WorkflowAdapter
from state_prediction_env import puzzle_prompts
from workflow_dependency_env.adapter import SuiteAdapter

ROOT = Path(__file__).resolve().parents[2]


class SharedInductionTests(unittest.TestCase):
    def check_scope(self, messages, scope, public_prefix=""):
        system, user = messages
        self.assertEqual([system["role"], user["role"]], ["system", "user"])
        self.assertTrue(system["content"].startswith(public_prefix + scope))
        self.assertNotIn(scope, user["content"])
        return user["content"]

    def test_selection_and_interactive_protocols(self):
        for family in multi_select.DATA:
            instance = family + "01"
            for runner in (Selection, Interactive):
                with self.subTest(instance=instance, runner=runner.__module__):
                    env = runner(instance)
                    first, second = [row["id"] for row in env.train[:2]]
                    if family in ("MR", "OL") and runner is Interactive:
                        pooled, single = env.induction(), env.induction(second)
                        self.assertTrue(pooled[0]["content"].startswith(POOLED))
                        self.assertTrue(single[0]["content"].startswith(SINGLE))
                        self.assertEqual(single[1:-1], env.train[1]["messages"][1:])
                        self.assertEqual(pooled[1:], [message for row in env.train
                                                      for message in env.induction(row["id"])[1:]])
                        self.assertIn(f'"id":"{second}"', single[-1]["content"])
                        continue
                    pooled = self.check_scope(env.induction(), POOLED)
                    single = self.check_scope(env.induction(second), SINGLE)
                    self.assertIn(f'"id":"{first}"', pooled)
                    self.assertNotIn(f'"id":"{first}"', single)
                    self.assertIn(f'"id":"{second}"', single)
            env = Selection(instance)
            self.assertEqual(env.system, multi_select.system_message(family + "12"))
            for method in ("direct", "given_rules", "direct20", "qwen_twenty"):
                system = env.messages(env.tests[0], method, "sample skill")[0]["content"]
                if family == "OL" and method == "direct20":
                    self.assertIn("observation.reward", system)
                    self.assertEqual(system, multi_select.system_message("OL12", include_history=True))
                else:
                    self.assertEqual(system, env.system)
            self.assertEqual(env.system.count("### Answer"), 1)
            self.assertNotIn("### Answer", env.induction()[0]["content"])

    def test_ledger_queue_and_rail_use_shared_scope_and_public_evidence(self):
        for family, prefix, interface_keys, context_field in (
            ("dependency", "R", {"common_instructions", "tools"}, "terminal.task_success"),
            ("state_prediction", "Q", {"protocol", "inspection_colors", "branch_guide"}, "inspection_colors"),
            ("state_prediction", "R", {"task", "inspection_pairs", "branch_guide"}, "inspection_pairs"),
        ):
            for number in range(1, 13):
                instance = f"{prefix}{number:02}"
                with self.subTest(family=family, instance=instance):
                    adapter = FamilyInputs(family, instance)
                    rows = adapter.training(instance)
                    self.assertEqual(len(rows), 20)
                    self.assertEqual(set(adapter.instructions), interface_keys)
                    if family == "state_prediction":
                        guide = adapter.instructions["branch_guide"]
                        cases = (("BOTH_LEFT", "SPLIT", "BOTH_RIGHT") if prefix == "Q"
                                 else ("direct:", "indirect:", "disconnected:"))
                        for case in cases:
                            self.assertIn(case, guide)
                    pooled = adapter.induction_messages(instance)
                    self.assertIn(context_field, pooled[0]["content"])
                    state = family == "state_prediction"
                    prefix_text = adapter.merge_context() + "\n\n" if state else ""
                    interface = {} if state else {"interface": adapter.instructions}
                    self.assertEqual(json.loads(self.check_scope(pooled, POOLED, prefix_text)),
                                     {**interface, "trajectories": rows})
                    for row in rows:
                        single = adapter.induction_messages(instance, row["id"])
                        self.assertIn(context_field, single[0]["content"])
                        self.assertEqual(json.loads(self.check_scope(single, SINGLE, prefix_text)),
                                         {**interface, "trajectories": [row]})

    def test_balanced_boolean_protocols(self):
        from skill_experiments.bool_protocol import FEEDBACK, STRUCTURE, TASKS, learning_context, merge_messages, messages

        for family in ("MX", "OD", "CO", "HT"):
            instance = family + "02"
            adapter = evidence(instance)
            rows = adapter.training(instance)
            obs = rows[0]["initial_observation"]
            common = learning_context(family, options=obs["options"])
            pooled, single = (adapter.induction_messages(instance, trace) for trace in (None, rows[1]["id"]))
            for prompt in (pooled, single, messages(family, obs), merge_messages(common, [("H02", "Example")])):
                system, user = prompt
                self.assertTrue(system["content"].startswith(common + "\n\n"))
                self.assertEqual(system["content"].count(common), 1)
                self.assertNotIn(common, user["content"])
                task, facts, syntax = TASKS[family]
                for section in (task, *facts, syntax, STRUCTURE, FEEDBACK, json.dumps(obs["options"])):
                    self.assertEqual(system["content"].count(section), 1)
                    self.assertNotIn(section, user["content"])
            self.assertIn(POOLED, pooled[0]["content"])
            self.assertIn(SINGLE, single[0]["content"])
            history = [json.loads(line) for line in pooled[1]["content"].splitlines()]
            self.assertEqual(len(history), 20)
            self.assertEqual(json.loads(single[1]["content"]), history[1])

    def test_environment_specific_skill_requirements(self):
        from gift_box_env.dataset import prompt

        gift = Interactive("GB01")
        for trace in (None, gift.train[0]["id"]):
            system = gift.induction(trace)[0]["content"]
            self.assertIn(prompt("induction"), system)
            self.assertIn(gift.skill_context, system)
            self.assertNotIn("Example action shape", system)
            self.assertIn("Example action shape", gift.system)
        for family in multi_select.DATA:
            selection = Selection(family + "01")
            self.assertIn("complete set of applicable IDs", selection.induction()[0]["content"]
                          .replace("\n", " "))

    def test_state_and_dependency_protocols(self):
        data = ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data"
        for adapter in (WorkflowAdapter(data), SuiteAdapter(data)):
            rows = adapter.training("W02")
            for trace, scope, expected in ((None, POOLED, rows), (rows[1]["id"], SINGLE, rows[1:2])):
                body = self.check_scope(adapter.induction_messages("W02", trace), scope)
                self.assertEqual(json.loads(body)["trajectories"], expected)
                system = adapter.induction_messages("W02", trace)[0]["content"]
                self.assertIn("without copying work-order IDs", system)
                self.assertNotIn("Cite trajectory IDs", system)
        data = ROOT / "storage/datasets/puzzle12_repaired_v4/P02"
        rows = json.loads((data / "public/training/learner_pack.json").read_bytes())["trajectories"]
        for trace, scope, expected in ((None, POOLED, rows), (rows[1]["id"], SINGLE, rows[1:2])):
            body = self.check_scope(puzzle_prompts.induction_messages(data, trace), scope, puzzle_prompts.merge_context(data) + "\n\n")
            self.assertEqual(json.loads(body)["trajectories"], expected)
            self.assertIn("a section for each glyph", puzzle_prompts.induction_messages(data, trace)[0]["content"])
        rows = install_dataset.training("CU02")
        for subset, scope in ((rows, POOLED), (rows[1:2], SINGLE)):
            body = self.check_scope(install_dataset.induction_messages(subset), scope)
            self.assertEqual(json.loads(body)["trajectories"], subset)
            self.assertIn("without copying work-order IDs", install_dataset.induction_messages(subset)[0]["content"])
