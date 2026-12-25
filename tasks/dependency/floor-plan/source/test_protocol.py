from copy import deepcopy
import json
from pathlib import Path
import unittest

from .protocol import OFFICES, ProtocolOrder, cases_for
from .training import recipes


def send(ep, name):
    action = {"action": {"name": name, "arguments": {"work_order_id": ep.task["work_order_id"]}}}
    final = json.dumps(action, separators=(",", ":"))
    return final, ep.step(final)["observation"]


def shortest_deliveries(ep, tools):
    """Count the first accepted routes by trying actor actions against the live backend."""
    # For a single-use AND graph, a set of applied operations determines the remaining state.
    frontier = {frozenset(): (ep, 1)}
    for calls in range(1, ep.order["remaining_calls"] + 1):
        accepted = 0
        for candidate, ways in frontier.values():
            _, receipt = send(deepcopy(candidate), "publish")
            if receipt["operation"]["status"] == "publication_accepted":
                accepted += ways
        if accepted:
            return calls, accepted
        following = {}
        for applied, (candidate, ways) in frontier.items():
            for name in tools - applied:
                branch = deepcopy(candidate)
                _, receipt = send(branch, name)
                if receipt["operation"]["status"] != "processing_completed" or receipt["work_order_ended"]:
                    continue
                state = applied | {name}
                if state in following:
                    representative, count = following[state]
                    following[state] = representative, count + ways
                else:
                    following[state] = branch, ways
        frontier = following
    raise AssertionError("No accepted route within the call budget")


class ProtocolTest(unittest.TestCase):
    def test_public_training_feedback(self):
        data = Path(__file__).parent / "data" / "public" / "instances"
        for office in OFFICES:
            with self.subTest(office=office):
                path = data / office / "TRAINING20.jsonl"
                rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
                self.assertEqual(len(rows), 20)
                for row, (generated, ep, _) in zip(rows, recipes(office), strict=True):
                    self.assertEqual(row, generated)
                    self.assertNotIn("author_only", json.dumps(row))
                    points = 0
                    for step in row["steps"]:
                        name = step["action"]["name"]
                        _, receipt = send(ep, name)
                        self.assertEqual(step["observation"], receipt)
                        status = receipt["operation"]["status"]
                        credit = status == "publication_accepted" or (
                            status == "processing_completed" and name in ep.needed)
                        self.assertEqual(step["reward"], int(credit))
                        points += int(credit)
                        self.assertEqual(receipt["process_score"], points / (len(ep.needed) + 1))
                    self.assertEqual(receipt["process_score"], ep.grade()["necessary_output_process_score"])
                    self.assertEqual(row["outcome"]["task_success"], ep.success)

    def test_evaluation_orders(self):
        data = Path(__file__).parent / "data"
        ids = [f"T{number:02d}" for number in range(1, 13)]
        for office in OFFICES:
            with self.subTest(office=office):
                questions = json.loads((data / "evaluation" / office / "QUESTIONS_12.json").read_text(encoding="utf-8"))
                answers = json.loads((data / "private" / office / "ANSWER_KEY.json").read_text(encoding="utf-8"))
                self.check_office(office, ids, questions, answers)

    def check_office(self, office, ids, questions, answers):
        self.assertEqual([q["id"] for q in questions], ids)
        self.assertEqual(set(answers), set(cases_for(office)))
        self.assertEqual(set(answers), set(ids))
        self.assertEqual(len({(q["initial"]["required_output"], q["initial"]["starting_stock"])
                              for q in questions}), 12)
        for question in questions:
            case = question["id"]
            with self.subTest(office=office, case=case):
                ep = ProtocolOrder(office, case)
                body = json.loads(ep.messages()[1]["content"])
                catalog = body.pop("tools")
                self.assertEqual(question["initial"], body)
                key = answers[case]
                tools = {name for name, entry in catalog.items() if "produces" in entry}
                self.assertEqual(shortest_deliveries(ep, tools),
                                 (key["minimum_total_calls"], key["optimal_order_count"]))
                for name in key["one_optimal_plan"]:
                    _, receipt = send(ep, name)
                    self.assertNotIn("process_score", receipt)
                    self.assertNotIn("reward", receipt)
                grade = ep.grade()
                self.assertTrue(grade["success_and_optimal"])
                self.assertEqual(grade["actual_calls"], key["minimum_total_calls"])
                self.assertEqual(grade["necessary_output_process_score"], 1.0)

    def test_paired_public_messages_and_rules(self):
        self.assertEqual(len({ProtocolOrder(office).reference() for office in OFFICES}), 12)
        for case in cases_for("FP01"):
            per_sheet = ProtocolOrder("FP01", case).messages()
            mosaic = ProtocolOrder("FP02", case).messages()
            self.assertEqual(per_sheet == mosaic, case in {"T01", "T08", "T10"})
            sheet_order = json.loads(per_sheet[1]["content"])
            mosaic_order = json.loads(mosaic[1]["content"])
            sheet_order.pop("starting_stock")
            mosaic_order.pop("starting_stock")
            self.assertEqual(sheet_order, mosaic_order)
            for office in OFFICES:
                with self.subTest(office=office, case=case):
                    ep = ProtocolOrder(office, case)
                    direct = ep.messages()
                    self.assertEqual(direct, per_sheet if int(office[2:]) % 2 else mosaic)
                    given = ep.messages("rules", ep.reference())
                    self.assertEqual(direct[0], given[0])
                    body = json.loads(given[1]["content"])
                    ref = body.pop("reference_context")
                    self.assertEqual(ref["kind"], "rules")
                    self.assertEqual(json.loads(ref["content"])["processing"], ep.rules)
                    self.assertEqual(body, json.loads(direct[1]["content"]))
                    if case == "T01":
                        self.assertEqual(ep.minimum_calls, 13 if int(office[2:]) % 2 else 12)

    def test_opening_and_inspection_include_prerequisites_of_supplied_outputs(self):
        for office in OFFICES:
            for case, (_, supplied) in cases_for(office).items():
                with self.subTest(office=office, case=case):
                    ep = ProtocolOrder(office, case)
                    expected = {"source_sheets", *supplied}
                    for _ in range(len(ep.rules)):
                        for rule in ep.rules.values():
                            if expected.intersection(rule["produces"]):
                                expected.update(rule["requires_all"])
                    self.assertEqual(ep.order["starting_stock"],
                                     "The supplied drawing contains " + ", ".join(sorted(expected)) + ".")
                    _, receipt = send(ep, "inspect")
                    self.assertEqual(receipt["observation"]["available_outputs"], sorted(expected))
                    self.assertEqual(receipt["observation"]["episode_completed_operations"], [])

    def test_repeating_supplied_work_tracks_its_origin(self):
        ep = ProtocolOrder("FP01", "T02")
        send(ep, "resolve_door_positions")
        _, receipt = send(ep, "inspect")
        self.assertEqual(receipt["observation"]["episode_completed_operations"], ["resolve_door_positions"])
        _, receipt = send(ep, "weld_endpoints")
        self.assertEqual(receipt["operation"]["status"], "candidate_void")
        grade = ep.grade()
        self.assertEqual(grade["terminal_cause"], "reprocessing_initially_spent_operation")
        self.assertIn("weld_endpoints", grade["initial_spent_operations"])
        self.assertEqual(grade["episode_completed_operations"], ["resolve_door_positions"])

    def test_public_transcript(self):
        ep = ProtocolOrder("FP01", "T02")
        messages = ep.messages()
        for tool in ("resolve_door_positions", "publish"):
            final, receipt = send(ep, tool)
            messages.extend([{"role": "assistant", "content": final},
                             {"role": "user", "content": ep.observation_message(receipt)}])
        path = Path(__file__).parent / "design/FP01-T02.messages.json"
        self.assertEqual(json.loads(path.read_text(encoding="utf-8"))["messages"], messages)
        self.assertEqual(ep.calls, 2)

    def test_rejection_and_private_fields(self):
        ep = ProtocolOrder("FP01", "T02")
        before = ep.work
        receipt = ep.step('{"action":{"name":"inspect","arguments":{"work_order_id":"wrong"}}}')["observation"]
        self.assertFalse(ep.done)
        self.assertEqual((ep.work, ep.calls), (before, 1))
        self.assertNotIn("reward", json.dumps(receipt))
        _, receipt = send(ep, "cut_openings")
        self.assertTrue(ep.done and ep.scrapped)
        self.assertNotIn("backend_transition_author_only", receipt)
        self.assertFalse(ep.grade()["success_and_optimal"])


if __name__ == "__main__":
    unittest.main()
