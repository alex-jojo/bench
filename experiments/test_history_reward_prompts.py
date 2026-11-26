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
                self.assertIn(guide, direct[0]["content"])
                self.assertEqual(histories[0], direct[0])
                evidence, case = histories[1]["content"].split("</reference>\n\nCurrent case\n")
                self.assertIn(env.train[0]["id"], evidence)
                self.assertEqual(case, direct[1]["content"])

    def test_interactive_references_only_change_the_user_message(self):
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
                        self.assertEqual(messages[0], direct[0])
                        payload = json.loads(messages[1]["content"])
                        ref = payload.pop("reference_context")
                        self.assertEqual(payload, json.loads(user["content"]))
                        self.assertEqual(ref["kind"], kind)
                        if content:
                            self.assertEqual(ref["content"], content)
                        else:
                            self.assertIn(env.train[0]["id"], ref["content"])
                            guide = reward_guide(instance).removesuffix(" Live test observations hide step rewards.")
                            self.assertEqual(messages[0]["content"].count(guide), 1)
                            self.assertNotIn(guide, ref["content"])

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
