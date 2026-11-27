import json
import re
import unittest

from report_refresh_env import command, get_suite
from report_refresh_env.verify_grouped_orders import graph_plans


class GroupedInventoryTests(unittest.TestCase):
    def setUp(self):
        self.suite = get_suite("grouped")

    def act(self, episode, name):
        action = command(name, episode.task["work_order_id"])
        return episode.step(json.dumps(action))["observation"]

    def test_both_conditions_see_the_same_stock_in_both_layouts(self):
        for question in self.suite.questions("R01"):
            direct = self.suite.session("R01", question).messages()
            body = json.loads(direct[1]["content"])
            self.assertNotIn("reference_context", body)
            self.assertIsInstance(body["starting_stock"], list)
            supplied = set(body["starting_stock"])
            outputs = {"base_worksheet", "source_rows", *(tool["produces"] for tool in body["tools"].values()
                                                         if "produces" in tool)}
            self.assertEqual(body["initially_missing_outputs"], sorted(outputs - supplied))
            for world in ("R01", "R02"):
                episode = self.suite.session(world, question)
                self.assertEqual(episode.messages(), direct)
                reference = self.suite.reference(world, "workshop")
                given = episode.messages("rules", reference)
                public = json.loads(given[1]["content"])
                self.assertEqual(public.pop("reference_context"), {"kind": "rules", "content": reference})
                self.assertEqual(public, body)
                self.assertEqual(given[0], direct[0])
                self.assertIn("base_worksheet", supplied)
                self.assertNotIn("create_base", public["tools"])
                self.assertEqual(episode.calls, 0)
                self.assertEqual(episode.work, body["resources"]["work_units"])
                inspected = self.act(episode, "inspect")["observation"]
                self.assertEqual(inspected["available_outputs"], sorted(supplied))
                self.assertEqual(inspected["episode_completed_operations"], [])

    def test_repeating_supplied_or_new_processing_voids_the_candidate(self):
        questions = {q["id"]: q for q in self.suite.questions("R01")}
        for case, setup, repeated in (
            ("T10", [], "load_dictionary"),
            ("T08", [], "expand_period"),
            ("T03", ["index_accounts"], "index_accounts"),
        ):
            with self.subTest(case=case, repeated=repeated):
                ep = self.suite.session("R01", questions[case])
                for name in setup:
                    self.assertEqual(self.act(ep, name)["operation"]["status"], "processing_completed")
                previous_work = ep.work
                receipt = self.act(ep, repeated)
                self.assertEqual(receipt["operation"]["status"], "candidate_void")
                self.assertTrue(receipt["work_order_ended"])
                self.assertEqual(ep.work, previous_work - 1)
                expected = "reprocessing_completed_stage" if setup else "reprocessing_initially_spent_operation"
                self.assertEqual(ep.grade()["terminal_cause"], expected)

    def test_shared_controls_reject_publication_before_two_processing_steps(self):
        processing = set(self.suite.public["tools"]) - {"inspect", "publish"}
        for world in self.suite.instances():
            for question in self.suite.questions(world)[8:]:
                for first_tool in [None, *sorted(processing)]:
                    episode = self.suite.session(world, question)
                    with self.subTest(world=world, question=question["id"], first_tool=first_tool):
                        if first_tool:
                            self.act(episode, first_tool)
                        if not episode.done:
                            self.assertEqual(self.act(episode, "publish")["operation"]["status"],
                                             "publication_rejected")
                        self.assertFalse(episode.grade()["task_success"])

    def test_reference_inputs_and_targets_match_all_optimal_replays(self):
        for world in self.suite.instances():
            rules = json.loads(self.suite.reference(world, "workshop"))
            processing = rules["processing"]
            producers = [tool for tool, op in processing.items() if "source_rows" in op["produces"]]
            self.assertEqual(producers, ["expand_" + self.suite.configs[world]["layers"][-1][0]])
            self.assertEqual(set(processing["map_lines"]["requires_all"]), {"source_rows", "dictionary_attached", "account_index"})
            for question in self.suite.questions(world):
                episode = self.suite.session(world, question)
                self.assertNotIn("source_register", question["initial"])
                self.assertEqual(set(rules), {"scope", "processing", "report_forms", "planning"})
                available = set(re.findall(r"\(([a-z_]+)\)", question["initial"]["starting_stock"]))
                plan = min(graph_plans(processing, available, question["initial"]["required_output"]))
                for action in plan[:-1]:
                    self.assertTrue(set(processing[action]["requires_all"]) <= available)
                    receipt = self.act(episode, action)
                    self.assertEqual(receipt["operation"]["status"], "processing_completed")
                    after = set(receipt["observation"]["available_outputs"])
                    self.assertEqual(after - available, set(processing[action]["produces"]))
                    available = after
                    if action == "map_lines":
                        self.assertNotIn("source_rows", available)
                    if action == "aggregate":
                        self.assertTrue(available.isdisjoint({"source_rows", "mapped_rows"}))
                self.assertIn(question["initial"]["required_output"], available)
                self.act(episode, "publish")
                self.assertTrue(episode.grade()["success_and_optimal"])

    def test_mapping_rejects_incomplete_inventory(self):
        for world in ("R01", "R02"):
            for q in self.suite.questions(world):
                ep = self.suite.session(world, q)
                if ep.needed and ep.required_output == "mapped_rows":
                    self.assertEqual(self.act(ep, "map_lines")["operation"]["status"], "candidate_void")
                    self.assertEqual(ep.grade()["terminal_cause"], "missing_processing_prerequisite")

    def test_same_receipt_can_require_opposite_first_expansions(self):
        question = self.suite.questions("R01")[10]
        openings = []
        for pair, first, wrong in [(("R01", "R02"), "expand_store", "expand_account"),
                                   (("R07", "R08"), "expand_account", "expand_store")]:
            for world in pair:
                episode = self.suite.session(world, question)
                openings.append((episode.messages(), self.act(episode, "inspect")))
                self.assertEqual(self.act(episode, first)["operation"]["status"], "processing_completed")
                fresh = self.suite.session(world, question)
                self.assertEqual(self.act(fresh, wrong)["operation"]["status"], "candidate_void")
                self.assertEqual(fresh.grade()["terminal_cause"], "missing_processing_prerequisite")
        self.assertTrue(all(opening == openings[0] for opening in openings))

    def test_physical_catalog_requires_opposite_preparation(self):
        for world, first, second in [("R01", "index_accounts", "load_dictionary"),
                                     ("R02", "load_dictionary", "index_accounts")]:
            for idx in (0, 1, 7):
                q = self.suite.questions(world)[idx]
                with self.subTest(world=world, case=q["id"]):
                    wrong = self.suite.session(world, q)
                    self.assertEqual(self.act(wrong, second)["operation"]["status"], "candidate_void")
                    ep = self.suite.session(world, q)
                    self.assertEqual(self.act(ep, first)["operation"]["status"], "processing_completed")
                    self.assertEqual(self.act(ep, second)["operation"]["status"], "processing_completed")
                    for token, code in ep.reference_data["source_codes_by_token"].items():
                        self.assertEqual(ep.account_index[code], token)
                        self.assertEqual(ep.bound[token], (code, ep.dictionary[code]))
                    if idx == 7:
                        for step in ("map_lines", "aggregate", "publish"):
                            self.act(ep, step)
                        self.assertTrue(ep.grade()["success_and_optimal"])

    def test_handoff_validates_the_contents_of_the_artifact(self):
        for n, field in [(0, "account_index"), (1, "bound")]:
            ep = self.suite.session("R01", self.suite.questions("R01")[n])
            self.act(ep, "index_accounts")
            if n == 1:
                self.act(ep, "load_dictionary")
            self.assertTrue(ep._accepted())
            getattr(ep, field).clear()
            self.assertEqual(self.act(ep, "publish")["operation"]["status"], "publication_rejected")
