import json
import unittest

from report_refresh_env import Episode, SuiteAdapter, command
from report_refresh_env.core import design_mechanism
from report_refresh_env.fixtures import verify


class ReportRefreshTests(unittest.TestCase):
    def setUp(self):
        self.suite = SuiteAdapter()
        self.questions = {q["id"]: q for q in self.suite.questions("R01")}

    def order(self, case="T01"):
        return self.suite.session("R01", self.questions[case])

    @staticmethod
    def act(ep, name, sheet=None):
        return ep.step(json.dumps(command(name, ep.task["work_order_id"], sheet)))["observation"]

    def test_frozen_suite_and_all_optima(self):
        result = verify()
        self.assertEqual(result["orders"], 12)
        self.assertEqual(result["optimal_traces_replayed"], 12)
        self.assertEqual((result["immediate_publications"], result["one_refresh_orders"]), (1, 11))
        for case in self.questions:
            ep = self.order(case)
            self.assertEqual((ep.work, ep.max_calls), (1, 3))
            self.assertIn(ep.minimum_calls, (1, 2))
        self.assertEqual(self.suite.instances(), ["R01"])
        with self.assertRaises(ValueError):
            self.suite.questions("R02")

    def test_wasted_last_slot_and_rejected_publication(self):
        ep = self.order()
        self.assertEqual(self.act(ep, "refresh", "freight")["operation"]["status"], "refresh_recorded")
        # Even refreshing an unsafe child with no slots left must not disclose the dependency.
        self.assertEqual(self.act(ep, "refresh", "net_revenue")["operation"]["status"], "no_refresh_slots")
        self.act(ep, "publish")
        grade = ep.grade()
        self.assertFalse(grade["scrapped"])
        self.assertEqual(grade["terminal_cause"], "publication_rejected")
        self.assertEqual(grade["work_units_spent"], 1)
        self.assertEqual(grade["necessary_output_process_score"], 0)

    def test_stale_input_voids_and_retains_prior_credit(self):
        # Use a multi-slot engine fixture to exercise credit retention after a later failure.
        task = dict(self.order().task, goal_key="earnings_pack", initial_work_units=3, call_budget=5)
        ep = Episode(design_mechanism("R01"), task)
        self.act(ep, "refresh", "sales")
        receipt = self.act(ep, "refresh", "margin")
        self.assertIs(receipt["observation"]["candidate_voided"], True)
        self.assertEqual(receipt["operation"], {"status": "candidate_void", "irreversible_failure": True})
        self.assertTrue(receipt["work_order_ended"])
        grade = ep.grade()
        self.assertTrue(grade["scrapped"])
        self.assertEqual(grade["work_units_spent"], 2)
        self.assertEqual(grade["necessary_output_process_score"], 1/4)
        with self.assertRaises(RuntimeError):
            self.act(ep, "publish")

    def test_last_call_can_publish_and_inspection_costs_no_work(self):
        ep = self.order()
        self.act(ep, "inspect")
        self.act(ep, "refresh", "sales")
        self.act(ep, "publish")
        grade = ep.grade()
        self.assertTrue(grade["task_success"])
        self.assertFalse(grade["success_and_optimal"])
        self.assertEqual(grade["qualified_call_efficiency"], 2/3)
        self.assertEqual(grade["work_units_spent"], 1)
        self.assertEqual(grade["necessary_output_process_score"], 1)

    def test_inspecting_an_open_candidate_does_not_certify_readiness(self):
        for case, accepted in (("T09", False), ("T11", True)):
            with self.subTest(case=case):
                ep = self.order(case)
                receipt = self.act(ep, "inspect")["observation"]
                self.assertEqual(set(receipt), {"work_order_id", "candidate_voided", "work_units", "remaining_calls"})
                self.assertIs(receipt["candidate_voided"], False)
                self.act(ep, "publish")
                self.assertEqual(ep.grade()["task_success"], accepted)

    def test_invalid_attempts_consume_calls_only(self):
        ep = self.order()
        with self.assertRaises(RuntimeError):
            ep.grade()
        for value in ("not JSON", json.dumps(command("refresh", "wrong-id", "sales")),
                      json.dumps(command("refresh", ep.task["work_order_id"], ["not a sheet"]))):
            ep.step(value)
        self.assertEqual(ep.grade()["terminal_cause"], "call_budget_exhausted")
        self.assertEqual(ep.grade()["work_units_spent"], 0)
        ep = self.order()
        result = self.act(ep, "delete")
        self.assertEqual(result["operation"]["status"], "unavailable_tool")
        ep.step("{}", usable=False)
        self.assertFalse(ep.done)

    def test_already_current_and_repeat_refresh(self):
        ep = self.order("T11")
        self.act(ep, "publish")
        self.assertTrue(ep.grade()["success_and_optimal"])
        task = dict(self.order("T12").task, supplied_refreshes=[], initial_work_units=3, call_budget=5)
        ep = Episode(design_mechanism("R01"), task)
        for sheet in ("refunds", "refunds", "net_revenue"):
            self.act(ep, "refresh", sheet)
        self.act(ep, "publish")
        grade = ep.grade()
        self.assertTrue(grade["task_success"])
        self.assertFalse(grade["success_and_optimal"])
        self.assertEqual(grade["new_required_outputs_completed"], 2)
        self.assertEqual(grade["minimum_total_calls"], 3)

    def test_public_question_isolation_and_supplied_work(self):
        ep = self.order("T07")
        body = json.loads(ep.messages()[1]["content"])
        self.assertEqual(body["supplied_refreshes"], ["sales", "volume", "freight"])
        self.assertEqual({t["function"]["name"] for t in body["tools"]}, {"refresh", "inspect", "publish"})
        self.assertNotIn("reference_context", body)
        for key in ("parents", "stale_sheets", "category", "minimum_total_calls", "reference_actions"):
            self.assertNotIn(key, json.dumps(body))
        self.assertEqual(json.loads(ep.messages("skill", "A public skill.")[1]["content"])
                         ["reference_context"]["content"], "A public skill.")
        self.act(ep, "refresh", "net_revenue")
        self.act(ep, "publish")
        self.assertTrue(ep.grade()["success_and_optimal"])
        fresh = self.order("T07")
        self.assertEqual((fresh.calls, fresh.work, fresh.done), (0, 1, False))
        tampered = {"id": "T07", "initial": {}}
        with self.assertRaises(ValueError):
            self.suite.session("R01", tampered)
