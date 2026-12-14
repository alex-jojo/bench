"""Check the evidence passed to models by history-conditioned methods."""
import json
import unittest
from types import SimpleNamespace

import multi_select
from experiments.four_systems.experiment import Env, PR
from skill_experiments.history_rewards import reward_guide
from skill_experiments.skillrefiner import inputs


class HistoryRewardPrompts(unittest.TestCase):
    def test_raw_history_conditions(self):
        for instance in ("GB01", "MR01", "OL01", "PR01"):
            with self.subTest(instance=instance):
                guide = reward_guide(instance)
                env = Env(instance)
                for rid in (None, env.train[0]["id"]):
                    self.assertIn(guide.removesuffix(" Live test observations hide step rewards."),
                                  env.induction(rid)[0]["content"])
                direct, given, histories = (
                    multi_select.messages(instance, "Q01", mode) for mode in ("direct", "given_rules", "direct20"))
                self.assertEqual(direct[0], given[0])
                self.assertIn(guide, histories[0]["content"])
                if instance.startswith("OL"):
                    self.assertNotIn("observation.reward", direct[0]["content"])
                    self.assertNotIn("task_success", direct[0]["content"])
                else:
                    self.assertEqual(histories[0], direct[0])
                case, evidence = histories[1]["content"].split("\n\n### Reference material (experiences)\n\n", 1)
                self.assertIn(env.train[0]["id"], evidence)
                self.assertEqual(case, direct[1]["content"])

    def test_interactive_references_and_history_instructions(self):
        skill = '  Check "item".\n</learned_skill>\n  '
        for instance in ("GB01", "MR01", "OL01", "PR01"):
            env = Env(instance)
            _, user = env.start(env.tests[0])
            for live in (False, True):
                direct = env.opening_messages(user, "direct", "", show_step_rewards=live)
                for method, kind, content in (("qwen_one", "skill", skill), ("given_rules", "rules", env.rules()),
                                              ("direct20", "experiences", "")):
                    with self.subTest(instance=instance, method=method, live=live):
                        messages = env.opening_messages(user, method, content, show_step_rewards=live)
                        if not (instance.startswith("OL") and method == "direct20"):
                            self.assertEqual(messages[0], direct[0])
                        if instance.startswith("OL"):
                            system = messages[0]["content"]
                            guide = reward_guide(instance).removesuffix(" Live test observations hide step rewards.")
                            self.assertEqual(system.count(guide), 1)
                            self.assertEqual("Live tool results omit reward" in system, not live)
                            self.assertEqual("top-level reward" in system, live)
                            self.assertNotIn("Live test observations hide step rewards.", system)
                        if instance.startswith(("MR", "OL")) and method == "direct20":
                            self.assertEqual(messages[-1], user)
                            self.assertEqual(messages[1:-1], env.induction()[1:])
                            self.assertEqual(sum(m["role"] == "system" for m in messages), 1)
                            continue
                        body, ref = messages[1]["content"].split(f"\n\n### Reference material ({kind})\n\n", 1)
                        self.assertEqual(body, user["content"])
                        if content:
                            self.assertEqual(ref, content)
                        else:
                            self.assertIn(env.train[0]["id"], ref)
                            guide = reward_guide(instance).removesuffix(" Live test observations hide step rewards.")
                            self.assertEqual(messages[0]["content"].count(guide), 1)
                            self.assertNotIn(guide, ref)

    def test_ol_step_guide_does_not_supply_training_examples(self):
        from onboarding_letter_env.core import messages as native_messages
        from multi_select.interactive import opening

        env = Env("OL01")
        case = env.tests[0]
        for method in ("direct", "given_rules"):
            for system, user in (opening(env.inst, case["id"], method),
                                 native_messages(case, method, env.inst)):
                with self.subTest(method=method):
                    text = system["content"]
                    self.assertEqual(text.count("### Historical records"), 1)
                    self.assertEqual(text.count("### Step rewards"), 1)
                    self.assertIn("It does not add missing sections.", text)
                    self.assertEqual(text.count("observation.reward"), 1)
                    self.assertIn("task_success", text)
                    self.assertNotIn("Reference material (experiences)", user["content"])
                    self.assertNotIn(env.train[0]["id"], user["content"])
                    self.assertEqual("Reference material (rules)" in user["content"], method == "given_rules")

    def test_refinement_preserves_step_and_terminal_feedback(self):
        for instance in ("GB01", "MR01", "OL01", "PR01"):
            with self.subTest(instance=instance):
                env = Env(instance)
                adapter = PR if instance.startswith("PR") else SimpleNamespace(
                    training=env.training, training_id=env.training_id, success=env.success, seed=lambda: "Public seed")
                files = inputs(adapter, instance)
                labels = json.loads(files["binary_rewards.json"])
                for raw, record in zip(files["traces.jsonl"].splitlines(), env.train, strict=True):
                    trace = json.loads(raw)
                    spans = [json.loads(span["output_text"]) for span in trace["spans"]]
                    self.assertIn(reward_guide(instance), spans[0]["task_context"].values())
                    self.assertEqual([s["step"] for s in spans if "step" in s], record["steps"])
                    self.assertIs(labels[trace["trace_id"]], env.success(record))
