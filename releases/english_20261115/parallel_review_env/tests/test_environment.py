"""Offline development checks. No model calls or generated trajectory files."""
import copy
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from parallel_review_env.catalog import CHECKS, FAILURE_CODES
from parallel_review_env.core import Session, required_checks, validate_case
from parallel_review_env.fixtures import DEFAULT_PROFILE, example, make_case
from parallel_review_env.serve import decode


def inspect(session, check):
    return session.step("inspect", {"application_id": session.initial()["application"]["application_id"], "check_id": check})


def report_for(observations, *, decision=None):
    entries = [{k: o[k] for k in ("check_id", "finding", "evidence_id")} for o in observations]
    return {"checks": entries, "decision": decision or (
        "approve" if all(o["finding"] == "consistent" for o in observations) else "request_changes")}


def submit(session, report):
    return session.step("submit_report", {"application_id": session.initial()["application"]["application_id"], "report": report})


def observations(session, checks):
    return [inspect(session, c)["observation"] for c in checks]


def profiles():
    for region, channel, data, onsite, tier in itertools.product(
        ("domestic", "overseas"), ("direct", "platform"), ("none", "anonymous", "personal"),
        (False, True), ("standard", "premium"),
    ):
        yield {"settlement_region": region, "settlement_channel": channel, "data_access": data,
               "onsite_service": onsite, "supplier_tier": tier}


def expected(profile):
    """Independent truth table expressed as membership predicates."""
    return {c for c, present in {
        "A": True, "B": True,
        "C": (profile["settlement_region"], profile["settlement_channel"]) == ("overseas", "direct"),
        "D": (profile["settlement_region"], profile["settlement_channel"]) == ("overseas", "platform"),
        "E": profile["data_access"] == "personal", "F": profile["onsite_service"] is True,
    }.items() if present}


class RewardTests(unittest.TestCase):
    def test_abdf_one_point_each_and_no_submit_point(self):
        s = Session(example(), training=True)
        seen = []
        for c in "DBAF":
            e = inspect(s, c)
            self.assertEqual(e["reward"], 1)
            self.assertEqual(e["cumulative_reward"], len(seen) + 1)
            self.assertEqual(e["max_points"], 4)
            seen.append(e["observation"])
        e = submit(s, report_for(seen))
        self.assertEqual(e["reward"], 0)
        self.assertEqual(e["progress"], 1)
        self.assertTrue(e["task_success"])

    def test_negative_material_finding_still_earns_point(self):
        s = Session(example(), training=True)
        e = inspect(s, "B")
        self.assertEqual(e["observation"]["finding"], "account_owner_mismatch")
        self.assertEqual(e["reward"], 1)

    def test_inapplicable_and_repeated_checks_zero(self):
        s = Session(example(), training=True)
        self.assertEqual(inspect(s, "C")["reward"], 0)
        first, second = inspect(s, "D"), inspect(s, "D")
        self.assertEqual(first["observation"], second["observation"])
        self.assertEqual(first["reward"], 1)
        self.assertEqual(second["reward"], 0)
        self.assertEqual(second["cumulative_reward"], 1)

    def test_failed_and_wrong_target_calls_zero_and_consume_budget(self):
        s = Session(example(), training=True)
        app = s.initial()["application"]["application_id"]
        attempts = [("inspect", {"application_id": "OTHER", "check_id": "A"}),
                    ("inspect", {"application_id": app, "check_id": "UNKNOWN"}),
                    ("inspect", {"application_id": app}), ("other", {}), ("inspect", [])]
        for n, (tool, args) in enumerate(attempts, 1):
            e = s.step(tool, args)
            self.assertFalse(e["observation"]["ok"])
            self.assertEqual(e["reward"], 0)
            self.assertEqual(e["remaining_calls"], 6 - n)
        self.assertEqual(s.points, 0)

    def test_every_profile_and_check_matches_reward_table(self):
        for p in profiles():
            self.assertEqual(required_checks(p), expected(p))
            for check in CHECKS:
                with self.subTest(profile=p, check=check):
                    s = Session(make_case(profile=p), training=True)
                    self.assertEqual(inspect(s, check)["reward"], int(check in expected(p)))

    def test_budget_exhaustion_is_real_and_cannot_continue(self):
        s = Session(example(), training=True)
        for _ in range(6):
            e = inspect(s, "X")
        self.assertTrue(e["done"])
        self.assertEqual(e["remaining_calls"], 0)
        self.assertEqual(e["termination_reason"], "tool_call_budget_exhausted")
        self.assertFalse(s.evaluation()["task_success"])
        with self.assertRaises(RuntimeError):
            inspect(s, "A")

    def test_sixth_call_may_be_a_successful_submission(self):
        p = {**DEFAULT_PROFILE, "data_access": "personal"}
        s = Session(make_case(profile=p), training=True)
        seen = observations(s, "ABDEF")
        e = submit(s, report_for(seen))
        self.assertEqual(e["step"], 6)
        self.assertTrue(e["task_success"])

    def test_full_points_without_submission_still_exhausts_budget(self):
        s = Session(example(), training=True)
        for c in "ABDFXY":
            event = inspect(s, c)
        self.assertEqual(event["cumulative_reward"], 4)
        self.assertEqual(event["progress"], 1)
        self.assertEqual(event["termination_reason"], "tool_call_budget_exhausted")
        self.assertFalse(s.evaluation()["task_success"])
        with self.assertRaises(RuntimeError):
            submit(s, {"checks": [], "decision": "request_changes"})

    def test_full_progress_does_not_imply_correct_report(self):
        s = Session(example(), training=True)
        seen = observations(s, "ABDF")
        e = submit(s, report_for(seen, decision="approve"))
        self.assertEqual(e["progress"], 1)
        self.assertFalse(e["task_success"])
        self.assertFalse(s.evaluation()["decision_correct"])


class ReportTests(unittest.TestCase):
    def test_good_and_bad_materials_can_both_be_successful_tasks(self):
        for name, decision in (("all_valid", "approve"), ("account_issue", "request_changes")):
            s = Session(example(name))
            seen = observations(s, "ABDF")
            submit(s, report_for(seen, decision=decision))
            self.assertTrue(s.evaluation()["task_success"])

    def test_extra_check_is_allowed_but_mislisting_it_fails(self):
        for mislist in (False, True):
            s = Session(example())
            irrelevant = inspect(s, "C")["observation"]
            seen = observations(s, "ABDF")
            submit(s, report_for(seen + ([irrelevant] if mislist else [])))
            self.assertEqual(s.evaluation()["task_success"], not mislist)

    def test_every_required_check_deletion_fails(self):
        for omitted in "ABDF":
            s = Session(example())
            seen = observations(s, [c for c in "ABDF" if c != omitted])
            submit(s, report_for(seen))
            self.assertFalse(s.evaluation()["task_success"])
            self.assertFalse(s.evaluation()["all_required_inspected"])

    def test_forged_unobserved_evidence_cannot_replace_execution(self):
        completed = Session(example())
        gold = report_for(observations(completed, "ABDF"))
        guessed = Session(example())
        submit(guessed, gold)
        ev = guessed.evaluation()
        self.assertTrue(ev["exact_applicable_set"])
        self.assertTrue(ev["decision_correct"])
        self.assertFalse(ev["findings_and_evidence_correct"])
        self.assertFalse(ev["task_success"])

    def test_wrong_finding_wrong_evidence_duplicates_and_schema_fail(self):
        for mode in ("finding", "evidence_id", "duplicate", "extra_key", "missing_key", "nonlist", "nondict"):
            s = Session(example())
            report = report_for(observations(s, "ABDF"))
            if mode in ("finding", "evidence_id"):
                report["checks"][0][mode] = "invented"
            elif mode == "duplicate":
                report["checks"].append(copy.deepcopy(report["checks"][0]))
            elif mode == "extra_key":
                report["unexpected"] = True
            elif mode == "missing_key":
                del report["decision"]
            elif mode == "nonlist":
                report["checks"] = {}
            else:
                report = None
            event = submit(s, report)
            self.assertTrue(event["done"])
            self.assertFalse(s.evaluation()["task_success"])

    def test_wrong_application_submission_also_ends_episode(self):
        s = Session(example())
        e = s.step("submit_report", {"application_id": "OTHER", "report": {}})
        self.assertTrue(e["done"])
        self.assertFalse(s.evaluation()["task_success"])

    def test_negative_material_does_not_allow_early_incomplete_report(self):
        s = Session(example())
        submit(s, report_for(observations(s, "B")))
        self.assertTrue(s.evaluation()["decision_correct"])
        self.assertFalse(s.evaluation()["task_success"])


class IndependenceTests(unittest.TestCase):
    def test_all_legal_orders_and_report_orders_for_all_profiles(self):
        count = 0
        for p in profiles():
            case = make_case(profile=p, faults=("B", "C", "X"))
            for order in itertools.permutations(sorted(expected(p))):
                s = Session(case, training=True)
                seen = observations(s, order)
                submit(s, report_for(list(reversed(seen))))
                self.assertTrue(s.evaluation()["task_success"])
                self.assertEqual(s.points, len(expected(p)))
                self.assertEqual(case, make_case(profile=p, faults=("B", "C", "X")))
                count += 1
        self.assertEqual(count, 1000)

    def test_each_check_can_be_first_and_observation_does_not_depend_on_order(self):
        for c in CHECKS:
            a, b = Session(example(), training=True), Session(example(), training=True)
            result = inspect(a, c)["observation"]
            inspect(b, "Y" if c != "Y" else "X")
            self.assertEqual(result, inspect(b, c)["observation"])

    def test_applicability_does_not_change_material_observation(self):
        first = make_case()
        second = copy.deepcopy(first)
        second["application"]["profile"] = {
            "settlement_region": "domestic", "settlement_channel": "direct", "data_access": "personal",
            "onsite_service": False, "supplier_tier": "premium",
        }
        for c in CHECKS:
            self.assertEqual(inspect(Session(first), c)["observation"], inspect(Session(second), c)["observation"])

    def test_each_material_failure_code_and_irrelevant_failure(self):
        for c in CHECKS:
            good, bad = make_case(key="same"), make_case(key="same", faults=(c,))
            self.assertEqual(good["application"], bad["application"])
            self.assertEqual(inspect(Session(good), c)["observation"]["finding"], "consistent")
            self.assertEqual(inspect(Session(bad), c)["observation"]["finding"], FAILURE_CODES[c])
        s = Session(make_case(faults=("C", "E", "X", "Y")))
        submit(s, report_for(observations(s, "ABDF")))
        self.assertTrue(s.evaluation()["task_success"])
        self.assertEqual(s.evaluation()["expected_decision"], "approve")

    def test_case_and_returned_values_are_isolated_and_resettable(self):
        case = example()
        s = Session(case, training=True)
        case["application"]["profile"]["data_access"] = "personal"
        first = inspect(s, "A")
        first["observation"]["facts"]["credential_name"] = "mutated"
        s.initial()["application"]["profile"]["data_access"] = "personal"
        self.assertEqual(inspect(s, "A")["observation"]["finding"], "consistent")
        s.reset()
        self.assertEqual(s.calls, 0)
        self.assertEqual(inspect(s, "A")["reward"], 1)

    def test_all_six_useful_checks_cannot_be_a_universal_plan(self):
        s = Session(example(), training=True)
        for check in "ABCDEF":
            event = inspect(s, check)
        self.assertTrue(event["done"])
        self.assertFalse(s.evaluation()["task_success"])


class InterfaceTests(unittest.TestCase):
    def test_test_messages_are_allowlisted_and_hide_all_rewards_and_correctness(self):
        for p in profiles():
            s = Session(make_case(profile=p))
            initial = s.initial()
            self.assertEqual(set(initial), {"environment", "request", "application", "tools", "tool_call_budget", "protocol"})
            seen = []
            for c in sorted(expected(p)):
                e = inspect(s, c)
                self.assertEqual(set(e), {"step", "observation", "remaining_calls", "done"})
                seen.append(e["observation"])
            e = submit(s, report_for(seen))
            self.assertEqual(set(e), {"step", "observation", "remaining_calls", "done", "termination_reason"})
            self.assertEqual(e["observation"], {"ok": True, "accepted": True})

    def test_strict_json_rejects_duplicates_and_nonstandard_constants(self):
        for text in ('{"tool":"inspect","tool":"submit_report"}', '{"a": NaN}', '{"a": Infinity}'):
            with self.assertRaises(ValueError):
                decode(text)

    def test_case_configuration_validation(self):
        for mutation in ("profile", "bool", "material", "handle", "facts"):
            case = example()
            if mutation == "profile":
                case["application"]["profile"]["data_access"] = "unknown"
            elif mutation == "bool":
                case["application"]["profile"]["onsite_service"] = 1
            elif mutation == "material":
                case["materials"].pop(next(iter(case["materials"])))
            elif mutation == "handle":
                case["application"]["material_handles"]["A"] = case["application"]["material_handles"]["B"]
            else:
                case["materials"][case["application"]["material_handles"]["B"]]["facts"]["account_owner_entity_id"] = False
            with self.assertRaises(ValueError):
                validate_case(case)

    def run_cli(self, args, payload):
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTHONIOENCODING": "utf-8"}
        return subprocess.run([sys.executable, "-B", "-m", "parallel_review_env.serve", *args],
                              input=payload, text=True, encoding="utf-8", capture_output=True,
                              cwd=Path(__file__).resolve().parents[2], env=env)

    def test_jsonl_cli_training_and_test_modes(self):
        fixture = example()
        s = Session(fixture)
        seen = observations(s, "ABDF")
        app = fixture["application"]["application_id"]
        calls = [{"tool": "inspect", "arguments": {"application_id": app, "check_id": c}} for c in "ABDF"]
        calls.append({"tool": "submit_report", "arguments": {"application_id": app, "report": report_for(seen)}})
        payload = "".join(json.dumps(c) + "\n" for c in calls)
        for args in ([], ["--training"], ["--training", "--feedback"]):
            child = self.run_cli(args, payload)
            self.assertEqual(child.returncode, 0, child.stderr)
            rows = [json.loads(x) for x in child.stdout.splitlines()]
            self.assertEqual(len(rows), 6)
            self.assertTrue(rows[-1]["done"])
            if args:
                self.assertEqual([r["reward"] for r in rows[1:]], [1, 1, 1, 1, 0])
                self.assertTrue(rows[-1]["task_success"])
            else:
                self.assertNotIn("task_success", rows[-1])
                self.assertNotIn("feedback_contract", rows[0])
        child = self.run_cli(["--feedback"], payload)
        self.assertNotEqual(child.returncode, 0)
        self.assertEqual(child.stdout, "")

    def test_cli_invalid_json_budget_and_early_eof(self):
        child = self.run_cli(["--training"], "not-json\n" * 6)
        self.assertEqual(child.returncode, 0)
        rows = [json.loads(x) for x in child.stdout.splitlines()]
        self.assertEqual(len(rows), 7)
        self.assertEqual(rows[-1]["termination_reason"], "tool_call_budget_exhausted")
        self.assertTrue(all(r["reward"] == 0 for r in rows[1:]))
        early = self.run_cli([], "")
        self.assertEqual(early.returncode, 2)
        self.assertEqual(len(early.stdout.splitlines()), 1)

    def test_custom_case_path(self):
        workspace = Path(os.environ.get("PR01_TEST_TMPDIR", Path(__file__).resolve().parents[2])).resolve()
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", prefix=".pr01-case-", suffix=".json",
                                         dir=workspace, delete=False) as handle:
            path = Path(handle.name)
            handle.write(json.dumps(example("all_valid")))
        try:
            app = example("all_valid")["application"]["application_id"]
            child = self.run_cli(["--case", str(path)], json.dumps({"tool": "submit_report", "arguments": {
                "application_id": app, "report": {"checks": [], "decision": "approve"}}}) + "\n")
            self.assertEqual(child.returncode, 0, child.stderr)
        finally:
            self.assertEqual(path.resolve().parent, workspace)
            path.unlink()


if __name__ == "__main__":
    unittest.main(verbosity=2)
