"""Exercise the shared-seed handoff using public fixtures and offline model responses."""
import json
from io import StringIO
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from skill_experiments import bool_downstream, bool_protocol, bool_skills, family_skills
from skill_experiments.family_inputs import FAMILIES, FamilyInputs
from skill_experiments.model import Settings
from skill_experiments.pipeline_test_support import offline
from state_transition_protocol import REFERENCE_GUIDE
from verification.test_bool_downstream import FixtureEncoder, NATIVE, fixture_runtime


class FamilySkillsTest(unittest.TestCase):
    def test_trace2skill_success_items_keep_instance_evidence(self):
        from component_upgrade_env.skill_adapter import ComponentAdapter
        from skill_experiments.family_inputs import ROOT, WORKSHOP
        from skill_experiments.puzzle_adapter import PuzzleAdapter
        from workflow_dependency_env.adapter import SuiteAdapter

        # Exercise each active success template through its public training adapter.
        adapters = {iid: bool_skills.evidence(iid) for iid in ("MX01", "CO01", "HT01", "OD01")}
        for iid in ("GB01", "PR01", "MR01", "OL01"):
            inputs = FamilyInputs("multi_select", iid, protocol="interactive")
            adapters[iid] = bool_skills.multi_select_trace_inputs(inputs)
        adapters["W01"] = SuiteAdapter(WORKSHOP)
        adapters["CU01"] = ComponentAdapter(FamilyInputs("dependency", "CU01"))
        adapters["P01"] = PuzzleAdapter(ROOT / "storage/datasets/puzzle12_short_v5")
        for iid, adapter in adapters.items():
            with self.subTest(instance=iid):
                row = next(r for r in adapter.training(iid) if adapter.success(r))
                system, user = adapter.analysis_messages(row)
                memory = system["content"].split("## Section 2: Success Memory Items", 1)[1]
                self.assertIn("same instance", memory)
                self.assertIn("each **Content** field", memory)
                self.assertIn("trajectory ID", memory)
                self.assertNotIn("not a task-specific detail", system["content"])
                self.assertNotIn("generalizable strategies", user["content"])

    def test_boolean_family_cli_matches_legacy_invocations(self):
        for iid in ("MX01", "OD01", "CO01", "HT01"):
            for command in (["trajectories"], ["messages", "--method", "qwen_one"],
                            ["messages", "--method", "qwen_twenty", "--trace", "H01"],
                            ["messages", "--method", "trace2skill", "--trace", "H02"]):
                with self.subTest(instance=iid, command=command):
                    with patch.object(sys, "argv", ["bool_skills", iid, *command]), patch("sys.stdout", new_callable=StringIO) as old:
                        bool_skills.main()
                    with patch.object(sys, "argv", ["family_skills", "boolean", iid, *command]), patch("sys.stdout", new_callable=StringIO) as new:
                        family_skills.main()
                    self.assertEqual(old.getvalue(), new.getvalue())

    def test_multiselect_trace_extraction_keeps_the_native_training_inputs(self):
        from skill_experiments.trace2skill import UpstreamTrace2Skill

        for iid in ("GB01", "PR01", "MR01", "OL01"):
            for protocol in ("interactive", "selection"):
                with self.subTest(instance=iid, protocol=protocol), tempfile.TemporaryDirectory() as tmp:
                    out = Path(tmp) / "skill"
                    args = ["family_skills", "multi_select", iid, "--protocol", protocol, "extract",
                            "--method", "trace2skill", "--config", "fixture.json", "--out", str(out)]
                    config = {"upstream": tmp, "endpoints": {}}
                    with patch.object(sys, "argv", args), patch.object(bool_skills, "extraction_runtime",
                            return_value=(config, Settings(), lambda _: 17, None)), patch.object(
                            UpstreamTrace2Skill, "check"), patch.object(UpstreamTrace2Skill, "extract",
                            return_value="Frozen fixture skill") as extract:
                        family_skills.main()
                    evidence, instance, _, _ = extract.call_args.args
                    records = evidence.training(instance)
                    self.assertEqual(len(records), 20)
                    self.assertTrue(evidence.analysis_messages(records[0]))
                    self.assertEqual((out / "SKILL.md").read_text(), "Frozen fixture skill")
                    self.assertFalse((out / "evaluation").exists())

    def test_component_trace_analysis_uses_installation_outcomes(self):
        from component_upgrade_env.skill_adapter import ComponentAdapter
        from skill_experiments.public_rules import with_public_rules

        for n in range(1, 13):
            iid = f"CU{n:02}"
            adapter = ComponentAdapter(FamilyInputs("dependency", iid))
            rows = adapter.training(iid)
            self.assertEqual([r["outcome"]["task_success"] for r in rows].count(True), 10)
            self.assertEqual(len(rows), 20)
            for row in rows:
                with self.subTest(trajectory=row["id"]):
                    system, user = with_public_rules(adapter.analysis_messages(row), adapter.public_rules(iid))
                    self.assertIn("outcome.task_success", system["content"])
                    self.assertIn("outcome.reason", system["content"])
                    self.assertNotIn("terminal.task_success", system["content"])
                    self.assertNotIn("success_and_optimal", system["content"])
                    heading = "# Success Memory Item" if row["outcome"]["task_success"] else "# Failure Cause Item"
                    self.assertIn(heading, system["content"])
                    log = user["content"].split("<agent_log>")[1].split("</agent_log>")[0]
                    self.assertEqual(json.loads(log), {"shared": adapter.public_interface(), "trajectories": [row]})

    def test_all_public_cases_and_frozen_inputs(self):
        suites = [(family, f"{prefix}{n:02}") for family, prefixes in FAMILIES.items()
                  for prefix in prefixes for n in range(1, 13)]
        for family, iid in suites:
            with self.subTest(family=family, instance=iid):
                adapter = FamilyInputs(family, iid)
                cases = adapter.public_cases()
                if family == "boolean":
                    observations = bool_downstream.public_cases(iid, adapter.boolean_evidence)
                self.assertEqual(len(cases), 12)
                queries = {adapter.creation_inputs(direct)["query"] for direct in cases.values()}
                self.assertGreater(len(queries), 1)
                for qid, direct in cases.items():
                    skill = adapter.skill_messages(qid, direct, "fixture skill")
                    self.assertEqual(skill[0], direct[0])
                    self.assertNotIn("fixture skill", str(direct))
                    creation = adapter.creation_inputs(direct)
                    self.assertNotRegex(str(creation).lower(), r"return exactly one json|one json object per turn|example action shape|send the final action on its own turn|emit the action immediately")
                    if family == "boolean":
                        native = observations[qid]
                        self.assertEqual(direct, bool_protocol.messages(adapter.prefix, native))
                        self.assertEqual(skill, bool_protocol.messages(adapter.prefix, native, "skill", "fixture skill"))
                        self.assertEqual(creation, bool_downstream.boolean_creation_inputs(
                            adapter.prefix, native, adapter.merge_context()))
                    elif family == "multi_select":
                        self.assertIn(adapter.selection.system, skill[0]["content"])
                        question = adapter.selection.test_case(qid)
                        self.assertEqual(skill, adapter.selection.case_opening(
                            question, "skill", "fixture skill", show_step_rewards=False))
                        self.assertEqual(adapter.retrieval_query(direct), adapter.selection.first_user(question)["content"])
                        expected = adapter.selection.initial_observation(question).copy()
                        if adapter.prefix == "PR":
                            initial = expected["initial_observation"].copy()
                            initial["protocol"] = initial["protocol"].removeprefix("One JSON object per turn with tool and arguments. ")
                            expected["initial_observation"] = initial
                        if adapter.prefix == "MR":
                            del expected["devices"]
                        elif adapter.prefix == "OL":
                            del expected["catalog"]
                        self.assertEqual(json.loads(creation["initial_observation"]), expected)
                        self.assertEqual(creation["context"], adapter.merge_context())
                    else:
                        body = json.loads(skill[1]["content"])
                        if family == "dependency" and adapter.prefix in ("W", "R", "CU"):
                            interface = json.loads(adapter.public_rules(iid))
                            self.assertEqual(skill[0]["content"].count(interface["common_instructions"]), 1)
                            self.assertNotIn('"tools":', skill[0]["content"])
                            self.assertEqual(body["tools"], interface["tools"])
                        elif family == "state_prediction":
                            self.assertEqual(creation["context"], adapter.public_rules(iid))
                            system = skill[0]["content"].replace(REFERENCE_GUIDE + "\n\n", "", 1)
                            self.assertTrue(system.startswith(creation["context"] + "\n\n"))
                        else:
                            self.assertIn(adapter.public_rules(iid), skill[0]["content"])
                        self.assertEqual(body.pop("reference_context"), {"kind": "skill", "content": "fixture skill"})
                        self.assertEqual(body, json.loads(direct[1]["content"]))
                        self.assertEqual(creation["initial_observation"], direct[1]["content"])
                ids = [r["id"] for r in adapter.training(iid)]
                self.assertEqual(len(set(ids)), 20)
                for ident in ids:
                    system, user = adapter.induction_messages(iid, ident)
                    self.assertIn(adapter.pyramid_context, system["content"])
                    self.assertNotRegex(str([system, user]).lower(), r"one json object per turn|example action shape|emit the action immediately")
                    self.assertIn(ident, user["content"])

    def test_pyramid_query_uses_decision_facts_independently_of_case_ids(self):
        adapter = FamilyInputs("multi_select", "GB01", protocol="selection")
        first = {"case": "Q01", "profile": {"birthday": True, "member": False}}
        query = adapter.pyramid_query(first)
        self.assertEqual(adapter.pyramid_query({**first, "case": "Q02"}), query)
        self.assertIn("birthday", query)
        self.assertNotIn("member", query)
        swapped = {**first, "profile": {"birthday": False, "member": True}}
        self.assertNotEqual(set(query.split()), set(adapter.pyramid_query(swapped).split()))

    def test_dependency_references_match_native_openings(self):
        from component_upgrade_env import install_dataset, installation
        from report_refresh_env.grouped import GroupedSuite
        from skill_experiments.family_inputs import WORKSHOP
        from workflow_dependency_env.adapter import SuiteAdapter
        from workflow_dependency_env.runner import correct_rules

        workshop = SuiteAdapter(WORKSHOP)
        workshop_case = workshop.questions("W01")[0]
        ledger = GroupedSuite()
        ledger_case = ledger.questions("R01")[0]
        upgrade_case = install_dataset.ORDERS["CU01"][0]
        for iid, qid, given in (
            ("W01", workshop_case["id"], workshop.session("W01", workshop_case).messages("rules", correct_rules(workshop, "W01"))),
            ("R01", ledger_case["id"], ledger.session("R01", ledger_case).messages("rules", ledger.reference("R01", "workshop"))),
            ("CU01", upgrade_case["work_order_id"], installation.messages(upgrade_case, "given_rules")),
        ):
            with self.subTest(instance=iid):
                adapter = FamilyInputs("dependency", iid)
                direct = adapter.public_cases()[qid]
                for kind, messages in (("rules", given), ("experiences", adapter.history_messages(qid)),
                                       ("skill", adapter.skill_messages(qid, direct, "Reuse the supplied stock."))):
                    self.assertEqual(messages[0], direct[0])
                    body = json.loads(messages[1]["content"])
                    self.assertEqual(body.pop("reference_context")["kind"], kind)
                    self.assertEqual(json.dumps(body, separators=(",", ":")), direct[1]["content"])

    def test_interactive_opening_matches_executor_and_selection_is_explicit(self):
        from experiments.four_systems.experiment import Env
        for prefix in FAMILIES["multi_select"]:
            iid = prefix + "01"
            env = Env(iid)
            case = env.tests[0]
            interactive = FamilyInputs("multi_select", iid)
            selection = FamilyInputs("multi_select", iid, protocol="selection")
            self.assertNotEqual(interactive.skill_schema, selection.skill_schema)
            self.assertIn("selected", selection.public_cases()[case["id"]][0]["content"])
            direct = interactive.public_cases()[case["id"]]
            raw = interactive.history_messages(case["id"])
            skill = interactive.skill_messages(case["id"], direct, "Learned from public histories.")
            for method, context, prepared in (("direct", "", direct), ("direct20", "", raw),
                                              ("skill", "Learned from public histories.", skill)):
                self.assertEqual(prepared, env.case_opening(case, method, context, show_step_rewards=False))
            for trace in (None, env.train[0]["id"]):
                self.assertIn(interactive.merge_context(), interactive.induction_messages(iid, trace)[0]["content"])

    def test_merge_and_top_five_without_pyramid(self):
        runtime = fixture_runtime(Settings())

        def command(family, iid, *args):
            with patch.object(sys, "argv", ["family_skills", family, iid, *map(str, args)]):
                family_skills.main()

        with tempfile.TemporaryDirectory() as tmp, offline(), \
             patch.object(bool_skills, "extraction_runtime", return_value=runtime), \
             patch.object(bool_downstream, "extraction_runtime", return_value=runtime), \
             patch("skill_experiments.bge_top5.QwenEncoder", FixtureEncoder):
            for family, iid in (("multi_select", "GB01"), ("multi_select", "PR01"),
                                ("dependency", "R01"), ("state_prediction", "R01")):
                with self.subTest(family=family):
                    adapter = FamilyInputs(family, iid)
                    base = Path(tmp) / family / iid
                    seeds = base / "seeds"
                    command(family, iid, "extract", "--method", "qwen_twenty", "--config", "fixture", "--out", seeds)
                    hashes = []
                    for method in ("qwen_merge20", "bge_top5"):
                        out = base / method
                        command(family, iid, "downstream", "--method", method, "--config", "fixture",
                                "--seeds", seeds, "--out", out)
                        hashes.append(json.loads((out / "SOURCE.json").read_bytes())["skills"])
                        for case, direct in adapter.public_cases().items():
                            messages = json.loads((out / "cases" / case / "messages.json").read_bytes())
                            self.assertEqual(messages[0], direct[0])
                            if family == "multi_select":
                                path = (out / "SKILL.md" if method == "qwen_merge20"
                                        else out / "cases" / case / "TASK_SKILL.md")
                                ref = path.read_text(encoding="utf-8")
                                self.assertTrue(ref.strip())
                                self.assertEqual(messages, adapter.selection.case_opening(
                                    adapter.selection.test_case(case), method, ref, show_step_rewards=False))
                            else:
                                body = json.loads(messages[1]["content"])
                                self.assertEqual(body.pop("reference_context")["kind"], "skill")
                                self.assertEqual(body, json.loads(direct[1]["content"]))
                    self.assertEqual(len(hashes[0]), 20)
                    self.assertEqual(*hashes)
                    merge = json.loads((base / "qwen_merge20/calls/000001/request.json").read_bytes())["messages"]
                    self.assertIn(adapter.merge_context(), merge[0]["content"])
                    self.assertEqual(merge[1]["content"].count("## Source "), 20)
                    rankings = json.loads((base / "bge_top5/RANKINGS.json").read_bytes())
                    self.assertTrue(all(len({r["id"] for r in ranks}) == 5 for ranks in rankings.values()))

    def test_pending_histories_validate_before_model_access(self):
        with tempfile.TemporaryDirectory() as tmp:
            for family, iid, filename in [("dependency", "FP01", "TRAINING20.jsonl"),
                                          ("state_prediction", "TK01", "histories.json")]:
                with self.subTest(instance=iid):
                    adapter = FamilyInputs(family, iid)
                    path = Path(tmp) / filename
                    adapter.history_path = path
                    with self.assertRaisesRegex(ValueError, "Missing"):
                        adapter.training(iid)
                    rows = [{"id": f"H{i:02}", "instance_id": iid, "steps": []} for i in range(1, 21)]

                    def write(values):
                        path.write_text(json.dumps(values) if path.suffix == ".json" else
                                        "\n".join(map(json.dumps, values)), encoding="utf-8")

                    write(rows[:12])
                    with self.assertRaisesRegex(ValueError, "found 12"):
                        adapter.training(iid)
                    write(rows[:19] + rows[:1])
                    with self.assertRaisesRegex(ValueError, "distinct"):
                        adapter.training(iid)
                    write(rows)
                    selected = json.loads(adapter.induction_messages(iid, "H03")[1]["content"])
                    self.assertEqual(selected["trajectories"], rows[2:3])

    @unittest.skipUnless((NATIVE / "skill_pyramid/api.py").is_file(), "Requires the pinned SkillPyramid checkout")
    def test_all_methods_share_the_same_twenty_sources(self):
        runtime = fixture_runtime(Settings())

        def command(family, iid, *args):
            with patch.object(sys, "argv", ["family_skills", family, iid, *map(str, args)]):
                family_skills.main()

        with tempfile.TemporaryDirectory() as tmp, offline(), \
             patch.object(bool_skills, "extraction_runtime", return_value=runtime), \
             patch.object(bool_downstream, "extraction_runtime", return_value=runtime), \
             patch("skill_experiments.bge_top5.QwenEncoder", FixtureEncoder):
            for family, iid in [("multi_select", "GB01"), ("dependency", "R01"), ("state_prediction", "R01")]:
                with self.subTest(family=family):
                    base = Path(tmp) / family
                    seeds, organized = base / "seeds", base / "organized"
                    command(family, iid, "extract", "--method", "qwen_twenty", "--config", "fixture", "--out", seeds)
                    self.assertEqual(len(list((seeds / "calls").glob("*/raw_response.json"))), 20)
                    if family == "state_prediction":
                        with self.assertRaisesRegex(ValueError, "matching qwen_twenty"):
                            bool_downstream.read_seeds(Path(tmp) / "dependency/seeds", iid, FamilyInputs(family, iid))
                    command(family, iid, "downstream", "--method", "all", "--config", "fixture", "--seeds", seeds,
                            "--pyramid-root", NATIVE, "--out", organized)
                    rules = FamilyInputs(family, iid).public_rules(iid)
                    for path in (organized / "skillpyramid/calls").glob("*/request.json"):
                        self.assertIn(rules, json.loads(path.read_bytes())["messages"][0]["content"])
                    group = json.loads((organized / "COMPLETE.json").read_bytes())
                    sources = []
                    for method in group["methods"]:
                        out = organized / method
                        source = json.loads((out / "SOURCE.json").read_bytes())
                        self.assertEqual(source["family"], family)
                        self.assertEqual(source["source_combined_sha256"], group["source_combined_sha256"])
                        sources.append(source["skills"])
                        self.assertEqual(len(list((out / "cases").glob("*/messages.json"))), 12)
                    self.assertEqual(len(sources[0]), 20)
                    self.assertEqual(sources, [sources[0]] * 3)
                    for ranks in json.loads((organized / "bge_top5/RANKINGS.json").read_bytes()).values():
                        self.assertEqual(len({r["id"] for r in ranks}), 5)
                    for path in (seeds / "individual_skills").glob("*.md"):
                        leaf = organized / "skillpyramid/collection/L0" / path.stem / "SKILL.md"
                        self.assertTrue(leaf.read_bytes().endswith(path.read_bytes()))
