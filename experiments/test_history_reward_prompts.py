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
                self.assertIn(guide, env.reference_histories())
                for rid in (None, env.train[0]["id"]):
                    self.assertIn(guide, "\n".join(m["content"] for m in env.induction(rid)))
                direct, given, histories = (
                    multi_select.messages(instance, "Q01", mode) for mode in ("direct", "given_rules", "direct20"))
                self.assertEqual(direct[0], given[0])
                self.assertNotIn(guide, json.dumps(direct + given))
                evidence, case = histories[1]["content"].split("</reference>\n\nCurrent case\n")
                self.assertIn(guide, evidence)
                self.assertEqual(case, direct[1]["content"])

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
