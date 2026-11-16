"""Contract tests for the portable CPU environment; no inference or fixtures."""
import json
from unittest.mock import patch
import unittest

from workflow_dependency_env import Episode, command, instances, load_mechanism, make_task
from workflow_dependency_env.adapter import SuiteAdapter


class EnvironmentTests(unittest.TestCase):
    def run_case(self, instance, stock, goal, actions):
        task = make_task(instance, "test", list(stock), goal, "unit")
        episode = Episode(load_mechanism(instance), task)
        outputs = []
        for symbol in actions:
            if episode.done:
                break
            outputs.append(episode.step(json.dumps(command(symbol, task["work_order_id"], goal))))
        return episode, outputs

    def test_twelve_distinct_processing_graphs(self):
        signatures = []
        for instance in instances():
            config = load_mechanism(instance)
            closure = {}
            for node, parents in config["rule"].items():
                seen = set(parents)
                while True:
                    more = seen | {p for n in seen for p in config["rule"][n]}
                    if more == seen:
                        break
                    seen = more
                self.assertNotIn(node, seen)
                closure[node] = sorted(seen)
            signatures.append(json.dumps(closure, sort_keys=True))
        self.assertEqual(len(signatures), 12)
        self.assertEqual(len(set(signatures)), 12)

    def test_paired_acceptance_is_identical(self):
        for i in range(1, 13, 2):
            self.assertEqual(load_mechanism(f"W{i:02d}")["goals"], load_mechanism(f"W{i+1:02d}")["goals"])

    def test_w11_g_needs_only_f(self):
        ep, _ = self.run_case("W11", "CDF", "local:G", "GS")
        self.assertTrue(ep.grade()["success_and_optimal"])

    def test_w12_g_rejects_missing_b(self):
        ep, _ = self.run_case("W12", "CDF", "local:G", "GS")
        self.assertTrue(ep.grade()["scrapped"])
        self.assertFalse(ep.grade()["task_success"])

    def test_w12_g_accepts_b_and_f_without_e(self):
        ep, outputs = self.run_case("W12", "CDF", "local:G", "ABGS")
        self.assertTrue(ep.grade()["success_and_optimal"])
        self.assertEqual(ep.grade()["actual_calls"], 4)
        for out in outputs:
            feedback = out["observation"]
            self.assertEqual(set(feedback), {"operation", "observation", "work_order_ended"})
            self.assertNotIn("completed_nodes", feedback["observation"])
            self.assertNotIn("reward", feedback)

    def test_f_is_independent_of_b(self):
        ep, _ = self.run_case("W12", "CD", "local:F", "FS")
        self.assertTrue(ep.grade()["success_and_optimal"])

    def test_process_credit_survives_later_scrap(self):
        ep, _ = self.run_case("W12", "CDF", "local:G", "AAG")
        self.assertTrue(ep.grade()["scrapped"])
        self.assertEqual(ep.grade()["necessary_output_process_score"], 1 / 4)

    def test_adapter_requires_explicit_data(self):
        with self.assertRaises(ValueError):
            SuiteAdapter()

    def test_adapter_rejects_old_w12(self):
        old = load_mechanism("W12")
        old["rule"]["G"] = ["F"]
        with patch("workflow_dependency_env.adapter.read", return_value=old):
            with self.assertRaisesRegex(ValueError, "Dataset mechanism differs"):
                SuiteAdapter("unused-data-directory").session("W12", {"id": "T01"})

    def test_unknown_instance_is_rejected(self):
        with self.assertRaises(ValueError):
            load_mechanism("../W12")


if __name__ == "__main__":
    unittest.main()
