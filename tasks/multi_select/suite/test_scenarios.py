"""Check public facts independently of the answer keys and the prose renderer."""
import unittest

from experiments.four_systems.experiment import Env
from meeting_room_env.core import DEVICES
from multi_select import INSTANCES, messages, question
from multi_select.scenarios import OPTION_GUIDANCE, SKILL_RULE_GUIDANCE
from onboarding_letter_env.core import CATALOG


class ScenarioTests(unittest.TestCase):
    def test_option_guidance_is_shared_by_learning_and_evaluation(self):
        from evaluation.baseline_suites import CONTROLS, METHODS, Suite
        from skill_experiments.family_inputs import FamilyInputs
        from skill_experiments.public_rules import skill_rules

        for instance in ("GB01", "PR01", "MR01", "OL01"):
            for protocol in ("interactive", "selection"):
                inputs = FamilyInputs("multi_select", instance, protocol=protocol)
                suite = Suite("multi_select", instance, protocol=protocol)
                learning = {
                    "skill_context": inputs.pyramid_context,
                    "shared": skill_rules(inputs.selection, instance),
                    "case_creation": inputs.creation_inputs(inputs.public_cases()["Q01"])["context"],
                    "single": inputs.induction_messages(instance, inputs.histories[0]["id"])[0]["content"],
                    "pooled": inputs.induction_messages(instance)[0]["content"],
                }
                for stage, system in learning.items():
                    with self.subTest(instance=instance, protocol=protocol, stage=stage):
                        self.assertEqual(system.count(OPTION_GUIDANCE), 1)
                        self.assertEqual(system.count(SKILL_RULE_GUIDANCE), 1)
                        self.assertIn("### Policy\n\n" + OPTION_GUIDANCE + "\n\n" + SKILL_RULE_GUIDANCE, system)
                for method in METHODS:
                    with self.subTest(instance=instance, protocol=protocol, method=method):
                        skill = "" if method in CONTROLS else "Example skill"
                        system, user = suite.opening("Q01", method, skill, None)
                        self.assertEqual(system["content"].count(OPTION_GUIDANCE), 1)
                        self.assertIn("### Policy\n\n" + OPTION_GUIDANCE, system["content"])
                        self.assertNotIn(SKILL_RULE_GUIDANCE, system["content"] + user["content"])

    def test_native_skill_prompts_include_rule_guidance(self):
        from experiments.four_systems.experiment import PR
        from gift_box_env.dataset import induction_messages
        from meeting_room_env.prompts import learning_rules
        from multi_select import instance_dir

        for text in (learning_rules(), PR.induction_messages("PR01")[0]["content"],
                     induction_messages(instance_dir("GB01"))[0]["content"]):
            self.assertEqual(text.count(SKILL_RULE_GUIDANCE), 1)

    def test_systems_define_every_public_fact_and_value(self):
        for family in ("GB", "PR", "MR", "OL"):
            instance = family + "01"
            env = Env(instance)
            system = env.execution_system(show_step_rewards=False)
            selection = messages(instance, "Q01")[0]["content"]
            heading = "### Fact definitions\n\n"
            with self.subTest(family=family):
                self.assertEqual(system.count(heading), 1)
                self.assertEqual(selection.count(heading), 1)
                glossary = system.split(heading)[1].split("\n\n")[0]
                self.assertIn(heading + glossary + "\n\n", selection)
                profiles = [question(instance, case["id"])["profile"] for case in env.tests]
                entries = dict(line.removeprefix("- ").split(" is ", 1) for line in glossary.splitlines())
                self.assertEqual(entries.keys(), profiles[0].keys())
                for field, definition in entries.items():
                    for value in {profile[field] for profile in profiles}:
                        self.assertRegex(definition, r"\b" + str(value).lower() + r"\b")

    def test_all_work_orders(self):
        for instance in INSTANCES:
            env = Env(instance)
            for q in env.tests:
                with self.subTest(instance=instance, case=q["id"]):
                    interactive = env.first_user(q)["content"]
                    selection = messages(instance, q["id"])[1]["content"]
                    family = instance[:2]
                    if family == "GB":
                        initial = q["initial"]
                        p = initial["order"]
                        birthday = "Yes" if p["birthday"] else "No"
                        wrap = "Yes" if p["gift_wrap"] else "No"
                        facts = ["is a store member." if p["member"] else "has no store membership.",
                                 "first purchase from this store." if p["first_order"] else "bought from this store before.",
                                 "requested courier delivery" if p["courier"] else "collect it at the counter"]
                        if birthday == wrap:
                            facts.append(f'"{birthday}" for both "Birthday occasion" and "Gift wrapping"')
                        else:
                            facts.extend([f'"{birthday}" for "Birthday occasion"', f'"{wrap}" for "Gift wrapping"'])
                        self.assertIn("empty box", interactive)
                        for key, name in initial["shelf"].items():
                            self.assertIn(f"| {key} | {name} |", interactive)
                    elif family == "PR":
                        app = q["initial"]["application"]
                        p = app["profile"]
                        facts = [p["supplier_tier"] + " supplier tier",
                                 "settled overseas" if p["settlement_region"] == "overseas" else "settled domestically",
                                 "through a payment platform" if p["settlement_channel"] == "platform" else "by direct payment",
                                 "work on site" if p["onsite_service"] else "provide all services off site",
                                 {"none": "no data access", "anonymous": "access to anonymous data",
                                  "personal": "access to personal data"}[p["data_access"]]]
                        self.assertIn("application " + app["application_id"], interactive)
                        self.assertIn("Supplier " + app["supplier_name"], interactive)
                        for check, handle in app["material_handles"].items():
                            self.assertIn(f"| {check} | {handle} · ", interactive)
                    elif family == "MR":
                        p = q["booking"]
                        facts = ["a large group" if p["large_meeting"] else "a small group",
                                 "join remotely" if p["remote_attendees"] else "attend in person",
                                 "This is a training session" if p["training"] else "no training session",
                                 "We'll have a presentation" if p["presentation"] else "haven't planned a presentation",
                                 "split into breakout groups" if p["breakout_groups"] else "stay together as one group"]
                        self.assertEqual(q["initial_on"], [])
                        self.assertIn("All devices are off", interactive)
                        self.assertIn("enable_device", interactive)
                        self.assertNotIn("Current position", interactive)
                        for key, name in DEVICES.items():
                            self.assertIn(f"| {key} | {name} |", interactive)
                    else:
                        p = q["flags"]
                        facts = ["I'm moving from another city." if p["cross_city_move"] else "I'm staying in the same city.",
                                 "I've requested relocation support." if p["support_requested"] else "I haven't requested relocation support.",
                                 "I'll usually work remotely." if p["normally_remote"] else "I'll usually work on site.",
                                 "The company will provide me with equipment." if p["company_equipment"]
                                 else "The company won't provide me with any equipment.",
                                 "I'll attend cohort training." if p["cohort_training"] else "I won't attend cohort training."]
                        note = 'From the new employee\n\n"' + "\n".join(facts) + '"'
                        self.assertEqual(interactive.count(note), 1)
                        self.assertEqual(selection.count(note), 1)
                        self.assertIn("draft is empty", interactive)
                        for key, template in CATALOG.items():
                            self.assertIn(f"| {key} | {template['title']} |", interactive.splitlines())
                        self.assertIn("add_section", interactive)
                        self.assertNotIn("reference", env.initial_observation(q)["work_order"])
                        for value in q["reference"].values():
                            self.assertNotIn(value, interactive)
                    for fact in facts:
                        self.assertIn(fact, interactive)
                        self.assertIn(fact, selection)
                    self.assertIn("12 calls", interactive)
                    self.assertNotIn("12 calls", selection)
