import json
import unittest

from report_refresh_env import command, get_suite
from report_refresh_env.build import verify


class ReportBuildTests(unittest.TestCase):
    def setUp(self):
        self.suite = get_suite("build")
        self.question = self.suite.questions("R01")[0]
        self.episode = self.suite.session("R01", self.question)
        self.oid = self.question["initial"]["work_order_id"]

    def act(self, name, sheet=None):
        return self.episode.step(json.dumps(command(name, self.oid, sheet)))["observation"]

    def test_all_winners_and_public_inputs(self):
        self.assertEqual(verify()["candidate_plans_checked"], 120)
        for q in self.suite.questions("R01"):
            direct = self.suite.session("R01", q).messages()
            self.assertEqual(direct, self.suite.session("R02", q).messages())
            public = json.loads(direct[1]["content"])
            self.assertEqual(public["existing_worksheets"], [])
            self.assertNotIn("reference_context", public)
            self.assertEqual(public["resources"]["work_units"], 1)
            for world in ("R01", "R02"):
                reference = self.suite.reference(world, "workshop")
                given = self.suite.session(world, q).messages("rules", reference)
                body = json.loads(given[1]["content"])
                self.assertEqual(body.pop("reference_context"), {"kind": "rules", "content": reference})
                self.assertEqual(body, public)
                self.assertEqual(given[0], direct[0])

    def test_wrong_sheet_uses_only_slot(self):
        self.assertEqual(self.act("create", "schedule_B")["operation"]["status"], "sheet_created")
        self.assertEqual(self.act("create", "schedule_C")["operation"]["status"], "no_creation_slots")
        self.assertEqual(self.act("publish")["operation"]["status"], "publication_rejected")
        self.assertEqual(self.episode.grade()["work_units_spent"], 1)
        self.assertEqual(self.episode.grade()["new_required_outputs_completed"], 0)

    def test_last_call_can_publish(self):
        self.act("inspect")
        self.act("create", "schedule_C")
        self.act("publish")
        self.assertTrue(self.episode.grade()["task_success"])
        self.assertFalse(self.episode.grade()["success_and_optimal"])
        with self.assertRaises(RuntimeError):
            self.act("publish")

    def test_invalid_tool_calls_do_not_build(self):
        self.act("refresh", "schedule_C")
        self.assertEqual(self.act("create", "typo")["operation"]["status"], "invalid_arguments")
        self.act("create", "schedule_C")
        grade = self.episode.grade()
        self.assertEqual(grade["terminal_cause"], "call_budget_exhausted")
        self.assertEqual(grade["necessary_output_process_score"], 0.5)
