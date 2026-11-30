import json
import unittest

from report_refresh_env.grouped import GroupedSuite
from report_refresh_env.grouped_histories import RELEASE
from report_refresh_env.verify_grouped_histories import PublicLedger


class PublicHistoryEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.suite = GroupedSuite()
        self.outputs = {k: v["produces"] for k, v in self.suite.public["tools"].items() if "produces" in v}

    def histories(self, world):
        path = RELEASE / "public" / "instances" / world / "TRAINING20.jsonl"
        return [json.loads(line) for line in path.read_bytes().splitlines()]

    def test_withholding_either_mapping_counterexample_leaves_ambiguity(self):
        for world in self.suite.instances():
            records = self.histories(world)
            for omitted in ("R15", "R16"):
                with self.subTest(world=world, omitted=omitted):
                    learner = PublicLedger([r for r in records if r["id"] != omitted], self.outputs)
                    with self.assertRaisesRegex(ValueError, "map_lines legality ambiguous"):
                        learner.reachable()

    def test_anonymous_ungraded_evidence_preserves_every_optimal_interleaving(self):
        histories = []
        for record in reversed(self.histories("R01")):
            steps = [{"action": {"name": step["action"]["name"]}, "observation": {
                "operation": {"status": step["observation"]["operation"]["status"]},
                "observation": {k: v for k, v in step["observation"]["observation"].items()
                                if k in ("work_units", "available_outputs")}}} for step in record["steps"]]
            initial = {k: record["initial"][k] for k in ("starting_stock", "resources")}
            histories.append({"initial": initial, "steps": steps})
        learner = PublicLedger(histories, self.outputs)
        query = self.suite.questions("R01")[2]["initial"]
        answers = learner.shortest_plans(query, learner.reachable())
        self.assertEqual(len(answers), 10)
        self.assertEqual({len(plan) for plan in answers}, {7})
        self.assertEqual({plan[0] for plan in answers}, {"index_accounts", "expand_period"})
