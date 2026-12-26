"""Offline checks for high-effort reviews. No model access is needed."""
import csv
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from .lite import EFFORT, FULL_PROMPT, PROMPT, PROTOCOL, prepare_case, read_prompt, score, validate_lite
from .lite_batch import encode, load, prepare, report, request_for
from .prepare import HERE, digest, read_json
from .run_lite import judge, run
from .validate import NAMES


def response(case, *findings):
    found = {f["label"] for f in findings}
    return dict(case_id=case["case_id"], findings=list(findings), dimensions=[
        dict(name=n, verdict="Found" if n in found else "Not found in this review") for n in NAMES])


class FindingsOnly(unittest.TestCase):
    def setUp(self):
        self.case = prepare_case(dict(
            case_id="sample", final_skills=[dict(id="S1", text="If A, choose Y. If B, choose X.")],
            reference_rules=[dict(id="R1", text="A and B can coincide. If A, choose only X.")],
            requirements=dict(review_protocol="skill_fidelity_v3", coverage_scope="instance-wide",
                              executor_visible_task_conventions=[])))
        self.issue = dict(label="Incorrect claim", reason="A requires X but the skill requires Y.",
                          skill_evidence=[dict(id="S1", quote="If A, choose Y.")],
                          reference_evidence=[dict(id="R1", quote="If A, choose only X.")])

    def test_clean_and_indeterminate(self):
        self.case["final_skills"][0]["text"] = "If A, choose only X."
        clean = response(self.case)
        validate_lite(self.case, clean)
        self.assertEqual(score(self.case, clean), 4)
        for verdict in ("Insufficient evidence", "Not applicable"):
            clean["dimensions"][0]["verdict"] = verdict
            self.assertIsNone(score(self.case, clean))

    def test_unsupported_verdict_and_extra_fields(self):
        review = response(self.case, self.issue)
        self.assertEqual(score(self.case, review), 3)
        for bad in (dict(review, findings=[]), dict(review, checks=[]),
                    dict(review, dimensions=review["dimensions"][:-1]),
                    dict(review, case_id="other"), dict(review, dimensions=response(self.case)["dimensions"])):
            with self.assertRaises(ValueError):
                validate_lite(self.case, bad)

    def test_quotes_are_required_verbatim_from_the_right_side(self):
        for evidence in ([], [dict(id="S1", quote="invented")], [dict(id="R1", quote="only X")]):
            with self.assertRaises(ValueError):
                score(self.case, response(self.case, dict(self.issue, skill_evidence=evidence)))
        with self.assertRaises(ValueError):
            score(self.case, response(self.case, dict(self.issue, reference_evidence=[])))

    def test_omission_allows_empty_skill_evidence(self):
        missing = dict(self.issue, label="Incomplete coverage", reason="No action for A.", skill_evidence=[])
        self.case["final_skills"] = []
        self.assertEqual(score(self.case, response(self.case, missing)), 3)

    def test_reject_legacy_verdict_and_finding(self):
        review = response(self.case)
        review["dimensions"].insert(3, dict(name="Unclear wording", verdict="Not found in this review"))
        with self.assertRaisesRegex(ValueError, "Expected 4 verdicts"):
            validate_lite(self.case, review)
        with self.assertRaisesRegex(ValueError, "Invalid label"):
            validate_lite(self.case, response(self.case, dict(self.issue, label="Unclear wording")))

    def test_counterexample_and_conflicting_actions(self):
        conflict = dict(self.issue, label="Unresolved conflict", reason="A and B both apply without priority.",
                        reference_evidence=[dict(id="R1", quote="A and B can coincide.")],
                        skill_evidence=[dict(id="S1", quote="If A, choose Y.", action="Y"),
                                        dict(id="S1", quote="If B, choose X.", action="X")])
        broad = dict(self.issue, label="Overgeneralization")
        for issue in (conflict, broad):
            with self.assertRaisesRegex(ValueError, "example"):
                score(self.case, response(self.case, issue))
        conflict["example"] = dict(facts="A and B hold.", expected_from_rule="X")
        self.assertEqual(score(self.case, response(self.case, self.issue, conflict)), 2)
        with self.assertRaisesRegex(ValueError, "Missing key evidence"):
            score(self.case, response(self.case, dict(conflict, reference_evidence=[])))
        conflict["skill_evidence"][1]["action"] = "Y"
        with self.assertRaisesRegex(ValueError, "incompatible"):
            score(self.case, response(self.case, conflict))
        self.case["reference_rules"][0]["text"] = "Choose Y exactly when A and B. Otherwise choose X."
        broad.update(reason="The trigger omits B.", reference_evidence=[dict(id="R1", quote="exactly when A and B")],
                     example=dict(facts="A only", expected_from_rule="X"))
        self.assertEqual(score(self.case, response(self.case, broad)), 3)

    def test_routing_witness_without_clean_feature_inventory(self):
        case = read_json(HERE / "rules/boolean/CO01.json")
        case["requirements"].update(coverage_scope="instance-wide", review_protocol="skill_fidelity_v3")
        case.update(case_id="routing", final_skills=[dict(id="S1", text="f = .py/.test.ts.")])
        original = encode(case)
        lite = prepare_case(case)
        self.assertEqual(encode(lite), original)
        self.assertIn("feature_checks", lite["requirements"]["feature_check_instructions"])
        with self.assertRaisesRegex(ValueError, "suffix definition"):
            score(lite, response(lite))
        issue = dict(label=NAMES[1], reason="TypeScript files do not satisfy f.",
                     feature=dict(name="f", reference_value=False, skill_value=True),
                     example=dict(facts="sdk/tests/payments/v1/custom/models/refund.test.ts",
                                  expected_from_rule="@example/core"),
                     skill_evidence=[dict(id="S1", quote="f = .py/.test.ts")],
                     reference_evidence=[dict(id="P1", quote="The filename ends with `.py`.")])
        self.assertEqual(score(lite, response(lite, issue)), 3)
        issue["feature"]["reference_value"] = True
        with self.assertRaisesRegex(ValueError, "opposite"):
            score(lite, response(lite, issue))


class LiteBatch(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "batch"
        self.key = "sol-high-boolean-CO01-qwen_one"
        prepare(self.root, keys=[self.key])
        jobs, prompt = load(self.root)
        self.case = jobs[self.key]["case"]
        self.request = request_for(jobs[self.key], prompt)
        self.assertNotIn(b"{{CASE_JSON}}", self.request)
        self.assertEqual(self.case["requirements"]["review_protocol"], "skill_fidelity_v3")
        manifest = read_json(self.root / "manifest.json")
        self.assertEqual(manifest["review_protocol"], PROTOCOL)
        self.assertEqual(manifest["effort"], "high")
        self.assertEqual(prompt, PROMPT.read_bytes())
        self.assertEqual(EFFORT, "high")

    def test_only_output_differs_in_rendered_request(self):
        manifest = read_json(HERE / "manifest.json")
        source = next(job for job in manifest["jobs"] if job["key"] == self.key)
        raw = (self.root / "inputs" / (self.key + ".json")).read_bytes()
        self.assertEqual(digest(raw), source["input_sha256"])
        original = FULL_PROMPT.read_bytes()
        self.assertEqual(digest(original), manifest["prompt_sha256"])
        payload = json.dumps(json.loads(raw), ensure_ascii=False, separators=(",", ":")).encode()
        full_request = original.replace(b"{{CASE_JSON}}", payload)
        self.assertEqual(self.request.partition(b"[Output]")[0], full_request.partition(b"[Output]")[0])
        self.assertEqual(self.request.partition(b"[Case to review]")[2],
                         full_request.partition(b"[Case to review]")[2])
        self.assertNotEqual(self.request, full_request)
        self.assertEqual(NAMES, ["Incomplete coverage", "Incorrect claim", "Overgeneralization", "Unresolved conflict"])
        for request in (self.request, full_request):
            self.assertNotIn(b"unclear wording", request.lower())
            self.assertNotIn(b"five dimensions", request.lower())
        output = self.request.decode().split("[Output]", 1)[1]
        template, _ = json.JSONDecoder().raw_decode(output[output.index("{"):])
        self.assertEqual([d["name"] for d in template["dimensions"]], NAMES)

    def test_refuse_to_shorten_review_criteria(self):
        changed = self.root / "changed.txt"
        changed.write_bytes(PROMPT.read_bytes().replace(b"[Calibration]", b""))
        with patch(__package__ + ".lite.PROMPT", changed):
            with self.assertRaisesRegex(ValueError, "Only the v3 output"):
                read_prompt()

    def test_high_transport(self):
        events = [{"type": "thread.started", "thread_id": "test"},
                  {"type": "item.completed", "item": {"type": "agent_message", "text": "{}"}},
                  {"type": "turn.completed", "usage": {"output_tokens": 100}}]
        output = b"\n".join(json.dumps(e).encode() for e in events)
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 0, output)) as cli:
            _, meta = judge(self.request, self.root)
        self.assertIn('model_reasoning_effort="high"', cli.call_args.args[0])
        self.assertEqual(cli.call_args.kwargs["input"], self.request)
        self.assertEqual(meta["usage"]["output_tokens"], 100)

    def test_retry_costs_resume_and_receipt_isolation(self):
        self.case["final_skills"][0]["text"] = "If A, choose X."
        # Use a fresh fixture so the reply need not judge the published text.
        fixture = self.root.parent / "source"
        (fixture / "inputs").mkdir(parents=True)
        case = dict(self.case, requirements=dict(review_protocol="skill_fidelity_v3",
                    coverage_scope="instance-wide", executor_visible_task_conventions=[]),
                    reference_rules=[dict(id="R1", text="If A, choose X.")])
        raw = encode(case)
        (fixture / "inputs" / (self.key + ".json")).write_bytes(raw)
        job = read_json(self.root / "manifest.json")["jobs"][0]
        job["input_sha256"] = job["source_input_sha256"] = digest(raw)
        (fixture / "manifest.json").write_bytes(encode(dict(review_protocol="skill_fidelity_v3", jobs=[job])))
        root = self.root.parent / "retry"
        prepare(root, fixture)
        meta = {"usage": {"output_tokens": 55}}
        with patch.dict(os.environ, {"CODEX_EXPERIMENT_ID": ""}), patch(
                __package__ + ".run_lite.judge", side_effect=[("{}", meta), (json.dumps(response(case)), meta)]) as cli:
            self.assertTrue(run(root, workers=1))
            self.assertTrue(run(root, workers=1))
            self.assertEqual(cli.call_count, 2)
            logs = list((root / "attempts" / self.key).glob("*.json"))
            self.assertEqual(sum(read_json(p)["usage"]["output_tokens"] for p in logs), 110)
            with (root / "report/unit_scores.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(next(csv.DictReader(f))["score_0_to_4"], "4")
            with (root / "report/method_summary.csv").open(encoding="utf-8-sig") as f:
                self.assertEqual(float(next(csv.DictReader(f))["instance_macro_mean_out_of_4"]), 4)
            receipt = root / "receipts" / (self.key + ".json")
            data = read_json(receipt)
            self.assertEqual(data["reasoning_effort"], "high")
            receipt.write_bytes(encode(dict(data, reasoning_effort="medium")))
            with self.assertRaisesRegex(ValueError, "Receipt mismatch"):
                run(root, offline=True)

    def test_dimension_rates_have_independent_denominators(self):
        jobs, _ = load(self.root)
        jobs["other"] = dict(jobs[self.key], key="other")
        clear = "Not found in this review"
        report(self.root, jobs, {
            self.key: dict(zip(NAMES, ["Found", clear, "Insufficient evidence", "Not applicable"])),
            "other": dict(zip(NAMES, [clear, "Insufficient evidence", "Found", "Not applicable"])),
        })
        with (self.root / "report/dimension_summary.csv").open(encoding="utf-8-sig") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual([row["dimension"] for row in rows], NAMES)
        self.assertEqual([row["definite"] for row in rows], ["2", "1", "1", "0"])
        self.assertEqual([row["defect_rate_pct"] for row in rows], ["50.0", "0.0", "100.0", ""])

    def test_legacy_lite_imports_inputs_only(self):
        path = self.root / "manifest.json"
        path.write_bytes(encode(dict(read_json(path), review_protocol="skill_fidelity_v3_lite")))
        with self.assertRaisesRegex(ValueError, "manifest"):
            load(self.root)
        (self.root / "receipts").mkdir()
        (self.root / "receipts" / (self.key + ".json")).write_bytes(b"{}")
        fresh = self.root.parent / "fresh"
        prepare(fresh, self.root)
        jobs, prompt = load(fresh)
        self.assertEqual(request_for(jobs[self.key], prompt), self.request)
        self.assertFalse((fresh / "receipts").exists())

    def test_no_overwrite_and_no_mixing_full_reviews(self):
        with self.assertRaises(FileExistsError):
            prepare(self.root, keys=[self.key])
        path = self.root / "manifest.json"
        path.write_bytes(encode(dict(read_json(path), review_protocol="skill_fidelity_v3")))
        with self.assertRaisesRegex(ValueError, "manifest"):
            load(self.root)

    def test_transport_error_and_invalid_reply_never_score(self):
        with patch.dict(os.environ, {"CODEX_EXPERIMENT_ID": ""}), patch(
                __package__ + ".run_lite.judge", side_effect=RuntimeError("provider unavailable")) as cli:
            self.assertFalse(run(self.root, workers=1))
            self.assertEqual(cli.call_count, 1)
        with patch.dict(os.environ, {"CODEX_EXPERIMENT_ID": ""}), patch(
                __package__ + ".run_lite.judge", return_value=("{}", {})) as cli:
            self.assertFalse(run(self.root, workers=1, attempts=2))
            self.assertEqual(cli.call_count, 2)
        self.assertFalse((self.root / "receipts").exists())
        with (self.root / "report/unit_scores.csv").open(encoding="utf-8-sig") as f:
            row = next(csv.DictReader(f))
            self.assertEqual((row["verified"], row["score_0_to_4"]), ("False", ""))

    def test_tampered_input_fails_before_submission(self):
        path = self.root / "inputs" / (self.key + ".json")
        path.write_bytes(encode(dict(self.case, case_id="changed")))
        with patch(__package__ + ".run_lite.judge") as cli:
            with self.assertRaisesRegex(ValueError, "Invalid lite input"):
                run(self.root)
            cli.assert_not_called()


if __name__ == "__main__":
    unittest.main()
