"""Contract tests for the portable CPU environment; no inference or fixtures."""
import json
from unittest.mock import patch
import unittest

from workflow_dependency_env import Episode, command, instances, load_mechanism, make_task
from workflow_dependency_env.adapter import SuiteAdapter
from workflow_dependency_env.core import COMMON_INSTRUCTIONS
from workflow_dependency_env.runner import correct_rules


class EnvironmentTests(unittest.TestCase):
    def test_public_prompt_and_optional_instance_rules(self):
        task = make_task("W01", "T01", ["A"], "local:F", "test")
        episode = Episode(load_mechanism("W01"), task)
        system, user = episode.messages()
        order = json.loads(user["content"])
        self.assertEqual(list(order), ["work_order_id", "title", "target", "required_output",
                                      "starting_stock", "resources", "remaining_calls", "submission_tool", "tools"])
        self.assertEqual(list(order["tools"]), task["tool_order"])
        self.assertEqual(order["required_output"], order["tools"]["calibrate_bench"]["produces"])
        self.assertTrue(all("requires_all" not in tool for tool in order["tools"].values()))
        self.assertNotIn("produces", order["tools"]["inspect"])
        rules = correct_rules(None, "W01")
        for kind, context in (("rules", rules), ("skill", "Reuse supplied outputs.")):
            other_system, other_user = episode.messages(kind, context)
            self.assertEqual(system, other_system)
            body = json.loads(other_user["content"])
            self.assertEqual(body.pop("reference_context"), {"kind": kind, "content": context})
            self.assertEqual(body, order)
        reference = json.loads(rules)
        self.assertEqual(reference["processing"]["assemble_unit"]["requires_all"],
                         [order["tools"][name]["produces"] for name in ("form_core", "shape_joint")])
        self.assertEqual(reference["product_acceptance"]["delivered"]["requires_all"],
                         [order["tools"]["package_unit"]["produces"]])

    def test_training_prompt_uses_same_public_tool_descriptions(self):
        task = make_task("W01", "T01", [], "local:F", "test")
        order = json.loads(Episode(load_mechanism("W01"), task).messages()[1]["content"])
        shared = {"tool_schemas": [{"function": {"name": name}} for name in task["tool_order"]]}
        rows = [{"id": "R01", "initial": {"target_code": "output:calibrate_bench"}}]
        with patch("workflow_dependency_env.adapter.read", return_value=shared):
            body = json.loads(SuiteAdapter("unused").render(rows))
        self.assertEqual(body["shared"], {"tools": order["tools"], "common_instructions": COMMON_INSTRUCTIONS})
        self.assertEqual(body["trajectories"], rows)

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
            self.assertEqual(set(feedback), {"operation", "observation", "work_order_ended", "process_score"})
            self.assertNotIn("completed_nodes", feedback["observation"])
            self.assertNotIn("reward", feedback)

    def test_f_is_independent_of_b(self):
        ep, _ = self.run_case("W12", "CD", "local:F", "FS")
        self.assertTrue(ep.grade()["success_and_optimal"])

    def test_process_credit_survives_later_scrap(self):
        ep, outputs = self.run_case("W12", "CDF", "local:G", "AAG")
        self.assertEqual([out["observation"]["process_score"] for out in outputs], [1 / 4, 1 / 4])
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
