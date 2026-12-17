"""Regression checks for the offline SkillRefiner input, worker and evaluation path."""
import io
import json
import os
from pathlib import Path
import subprocess
from types import SimpleNamespace
import tempfile
import unittest
from unittest.mock import MagicMock, patch

from .adapters import MailAdapter
from .model import Settings
from .model import RecordedModel, save
from .pipeline_test_support import OfflinePipeline as Pipeline
from .pipeline_test_support import mail_fixture, response
from .skillrefiner import PROTOCOL, QWEN_CONTEXT_V4, SkillRefiner, inputs, load_skill
from .skillrefiner_format import REJECTION_EFFECT, format_response, refinement_rollup, refinement_summary
from . import skillrefiner_state as legacy_state
from . import skillrefiner_summary as single_summary
from . import skillrefiner_prompts as refinement


class RefinerTest(unittest.TestCase):
    def test_cluster_and_merge_evidence(self):
        cases = [
            ("MX11", {}, "boolean", "excludes only that label"),
            ("MR01", {}, "multi_select", "initial state"),
            ("R01", {"skill_schema": "state_prediction/R/v1"}, "state_prediction", "before/action/after"),
            ("R01", {"family": "dependency"}, "dependency", "starting stock"),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for iid, attrs, family, guidance in cases:
                with self.subTest(family=family):
                    self.assertEqual(refinement.family_for(SimpleNamespace(**attrs), iid), family)
                    prompts = refinement.InstancePrompts(family, root)
                    candidate = SimpleNamespace(theme="candidate", suggested_edit="edit", soften=["claim"],
                                                reinforce=[], polarity="negative", n_traces=2, cluster_size=2,
                                                cluster_id=102)
                    for make, field in ((prompts.positive, "reinforce"), (prompts.negative, "soften")):
                        self.assertIn(guidance, make("seed", 2, 0, ""))
                        request = make("seed", 2, 2, "cluster evidence")
                        self.assertIn('"' + field + '"', request)
                        self.assertIn("cluster evidence", request)
                        self.assertIn("suggested_edit", request)
                    self.assertIn("Preserve valid steps", prompts.negative("seed", 2, 2, "example"))
                    audit = prompts.audit(2, candidate, "cluster evidence")
                    self.assertIn(guidance, audit)
                    self.assertIn("cluster evidence", audit)
                    self.assertIn('"supported"', audit)
                    save(root / "positive/a/summary.json", {"trace_id": "H01", "summary": "guess",
                                                            "observations": ["witnessed effect"]})
                    save(root / "negative/b/summary.json", {"trace_id": "H02", "summary": "counterexample",
                                                            "observations": []})
                    save(root / "negative/c/raw_content.txt", "raw text outside summaries")
                    merged = prompts.merge([candidate], SimpleNamespace(content="seed"), total_traces=2)
                    for part in (guidance, "H01 (positive)", "H02 (negative)", "witnessed effect",
                                 "counterexample", "Cluster 102", "precedence", '"proposed_content"'):
                        self.assertIn(part, merged)
                    self.assertNotIn("raw text outside summaries", merged)
                    self.assertNotIn("guess", merged)
                    self.assertIn("```markdown\nseed\n```", merged)
                    example = merged.splitlines()[-1]
                    normalized, status = format_response("merge", example, True, "stop")
                    self.assertEqual(status, "valid")
                    self.assertIn("\n# Task\n", json.loads(normalized)["proposed_content"])
                    old = refinement.InstancePrompts(family, root, profile=refinement.LEGACY_PROFILE)
                    for name in ("positive", "negative"):
                        self.assertEqual(getattr(old, name)("seed", 2, 2, "cluster evidence"),
                                         getattr(prompts, name)("seed", 2, 2, "cluster evidence"))
                    self.assertEqual(audit, old.audit(2, candidate, "cluster evidence"))
                    previous = old.merge([candidate], SimpleNamespace(content="seed"), total_traces=2)
                    self.assertIn('{"proposed_content":"<full revised skill>"', previous)
                    self.assertNotIn("```markdown", previous)
                    self.assertEqual(previous.split("Candidate edits")[1].split("in key_observations.")[0],
                                     merged.split("Candidate edits")[1].split("in key_observations.")[0])

    def test_archived_prompts_do_not_install_new_builders(self):
        for config in ({}, {"refinement_prompt": refinement.UPSTREAM}):
            with refinement.refinement_prompts(config, None):
                pass
        with self.assertRaisesRegex(ValueError, "Unknown SkillRefiner"):
            with refinement.refinement_prompts({"refinement_prompt": "unknown"}, None):
                pass

    def test_scoring_and_refinement_coverage_are_independent(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for iid, status in (("GB01", "complete"), ("GB02", "partial")):
                folder = root / iid / "skillrefiner"
                counts = {s: {"valid": 1, "repaired": 0, "rejected": 0} for s in REJECTION_EFFECT}
                counts["proposal"]["rejected"] = int(status == "partial")
                receipt = {"protocol": PROTOCOL, "format_counts": counts, "format_status": status}
                save(folder / "FROZEN.json", receipt)
                save(folder / "case_summary.json", {"tested": 12, **refinement_summary(folder)})
            rollup = refinement_rollup(root, ["GB02", "GB01"], "case_summary.json")
            self.assertEqual(rollup["refinement_format_status"], {"GB01": "complete", "GB02": "partial"})
            self.assertEqual(rollup["partial_format_instances"], ["GB02"])
            self.assertEqual(rollup["skillrefiner_protocol"], PROTOCOL)
            save(folder / "FROZEN.json", {**receipt, "format_status": "complete"})
            with self.assertRaisesRegex(ValueError, "Inconsistent"):
                refinement_summary(folder)
            save(folder / "FROZEN.json", {**receipt, "protocol": QWEN_CONTEXT_V4})
            with self.assertRaisesRegex(ValueError, "Expected"):
                refinement_summary(folder)
            save(folder / "case_summary.json", {"tested": 12})
            with self.assertRaisesRegex(ValueError, "Missing v5"):
                refinement_rollup(root, ["GB02"], "case_summary.json")

    def test_state_summary_reuses_single_baseline_evidence(self):
        from .family_inputs import FamilyInputs
        from .puzzle_adapter import PuzzleAdapter

        for iid in ("P01", "TK01", "Q01", "R01"):
            family = FamilyInputs("state_prediction", iid)
            rules = family.public_rules(iid)
            rows = family.training(iid)
            single = {r["id"]: family.induction_messages(iid, r["id"]) for r in rows}
            pooled = json.loads(family.induction_messages(iid)[1]["content"])["trajectories"]
            self.assertEqual(rows, pooled)
            frozen = SimpleNamespace(skill_schema="state_prediction/public-transitions", pack={"induction": single},
                                     training_id=family.training_id, training=family.training,
                                     public_rules=family.public_rules, seed=lambda: "Public seed",
                                     success=lambda r: bool(r.get("terminal_reward", r.get("reward"))))
            prompts = json.loads(inputs(frozen, iid)[single_summary.PROMPTS_FILE])
            historical = json.loads(inputs(frozen, iid, summary_profile=legacy_state.STATE_SUMMARY)[legacy_state.PROMPTS_FILE])
            for row in rows:
                with self.subTest(instance=iid, trace=row["id"]):
                    baseline = single[row["id"]]
                    system, user = prompts[iid + "/" + row["id"]]
                    self.assertEqual([system, user], single_summary.from_single_baseline(baseline))
                    self.assertEqual(historical[iid + "/" + row["id"]], legacy_state.summary_messages(family, iid, row, rules))
                    self.assertEqual(user, baseline[1])
                    self.assertEqual(system["content"].split("### Summary output")[0],
                                     baseline[0]["content"].split("### Skill output")[0])
                    self.assertEqual(system["content"].count(rules), 1)
            with self.assertRaisesRegex(ValueError, "Baseline evidence differs"):
                inputs(SimpleNamespace(**{**vars(frozen), "training": lambda _: [{**rows[0], "steps": []}]}), iid)
            if iid == "P01":
                puzzle = PuzzleAdapter(family.history_path.parents[3])
                self.assertEqual(json.loads(inputs(puzzle, iid)[single_summary.PROMPTS_FILE]), prompts)
        self.assertFalse(legacy_state.uses_state_summaries(FamilyInputs("dependency", "R01")))

    def test_summary_contract_preserves_single_history_requirements(self):
        from .bool_skills import evidence
        from .family_inputs import FamilyInputs
        from .induction_prompts import SINGLE

        families = [FamilyInputs("multi_select", prefix + "01", protocol=mode)
                    for prefix in ("GB", "PR", "MR", "OL") for mode in ("interactive", "selection")]
        families += [FamilyInputs("dependency", iid) for iid in ("R01", "W01", "CU01", "FP01")]
        adapters = [(a.instance, a) for a in families]
        adapters += [(iid, evidence(iid)) for iid in ("MX01", "OD01", "CO01", "HT01")]
        for iid, adapter in adapters:
            with self.subTest(iid=iid, schema=getattr(adapter, "skill_schema", None)):
                row = adapter.training(iid)[0]
                baseline = adapter.induction_messages(iid, adapter.training_id(row))
                system, *history = single_summary.from_single_baseline(baseline)
                self.assertEqual(history, baseline[1:])
                self.assertIn(SINGLE, system["content"])
                self.assertNotIn("Markdown skill", system["content"])
                self.assertIn(single_summary.OUTPUT, system["content"])
                for sentence in ("A failed episode can contain correct individual steps.",
                                 "Cite supporting trajectory IDs.", "Preserve exact tool names and item IDs.",
                                 "Cite observed steps without copying work-order IDs."):
                    self.assertEqual(sentence in system["content"], sentence in baseline[0]["content"])
                with self.assertRaisesRegex(ValueError, "single-history"):
                    single_summary.from_single_baseline(adapter.induction_messages(iid))

    def test_format_recovery_preserves_field_contents(self):
        skill = '# Title\r\n\r\nKeep "quotes", a literal \\n, and a tab\tbefore this text.'
        original = json.dumps({"proposed_content": skill, "confidence": 0.7})
        valid, state = format_response("merge", original, True, "stop")
        self.assertEqual(state, "valid")
        self.assertEqual(json.loads(valid)["proposed_content"], skill)
        broken = original.replace(r"\r\n", "\r\n").replace(r"\t", "\t")
        repaired, state = format_response("merge", broken, True, "stop")
        self.assertEqual(state, "repaired")
        self.assertEqual(json.loads(repaired), json.loads(original))
        data = {"summary": "Observed outcome.", "observations": ["The submitted label was excluded."]}
        repaired, state = format_response("summary", json.dumps(data) + ")", True, "stop")
        self.assertEqual((json.loads(repaired), state), (data, "repaired"))

    def test_invalid_outputs_cannot_become_evidence(self):
        good = '{"summary":"Observed outcome.","observations":[]}'
        for final, closed, finish in (
            (good, True, "length"), (good, False, "stop"), (good[:-1], True, "stop"),
            (good + good, True, "stop"), (good + " commentary", True, "stop"),
            ('{"summary":"<think>guess</think>","observations":[]}', True, "stop"),
            ('{"summary":"a","summary":"b","observations":[]}', True, "stop"),
            ('{"summary":"a","observations":[{}]}', True, "stop"),
            ('{"summary":"a"}', True, "stop"),
        ):
            with self.subTest(final=final, finish=finish, closed=closed), self.assertRaises(ValueError):
                format_response("summary", final, closed, finish)
        for text in ('{"proposed_content":""}', '{"proposed_content":"unfinished', '[]'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                format_response("merge", text, True, "stop")

    def test_cluster_format_recovery_and_ambiguous_proposals(self):
        proposal = {"theme": "Prerequisites", "soften": ["Early submission"],
                    "suggested_edit": "Check the product's rules and keep the literal \\'."}
        text = json.dumps(proposal)
        for broken in (text + "}", text.replace("product's", r"product\'s"), text + "\n" + json.dumps(proposal, sort_keys=True)):
            normalized, status = format_response("proposal", broken, True, "stop", polarity="negative")
            self.assertEqual((json.loads(normalized), status), (proposal, "repaired"))
        for ambiguous in (text + "\n" + json.dumps({**proposal, "theme": "A different edit"}),
                          text + text + text, text.replace('"soften":', '"reinforce":')):
            with self.assertRaises(ValueError):
                format_response("proposal", ambiguous, True, "stop", polarity="negative")
        verdict = {"supported": False, "reason": "The evidence does not support this edit."}
        with self.assertRaisesRegex(ValueError, "different JSON objects"):
            format_response("audit", json.dumps(verdict) + json.dumps({**verdict, "supported": 0}), True, "stop")
        normalized, status = format_response("audit", json.dumps(verdict) + "}", True, "stop")
        self.assertEqual((json.loads(normalized), status), (verdict, "repaired"))
        for wrong in ("false", None, 0):
            with self.assertRaisesRegex(ValueError, "boolean"):
                format_response("audit", json.dumps({**verdict, "supported": wrong}), True, "stop")

    def fixture_transport(self, counts, truncate_proposal=False):
        def transport(payload, meta):
            prompt = "\n".join(m["content"] for m in payload["messages"])
            if meta["endpoint"] == "test":
                answer = {"thought": "Offline fixture.", "action": {"name": "submit_priority",
                          "arguments": {"email_id": meta["case"], "priority": "P1"}}}
            elif meta.get("format_stage") == "summary":
                self.assertIn(single_summary.OUTPUT, prompt)
                row = json.loads(payload["messages"][1]["content"].splitlines()[-1])
                correct = row["feedback"]["correct"] if "feedback" in row else row["task_success"]
                outcome = "correct" if correct else "incorrect"
                counts[outcome] += 1
                themes = [
                    "Measure the height and canopy spread of the oak.",
                    "Measure the maple's canopy diameter and record tree height.",
                    "Record the height and crown width of the orchard tree.",
                    "Measure the tree from its base to the tallest branch.",
                    "Estimate the width of the tree canopy from its branches.",
                    "Refill the car's fuel tank and check the dashboard gauge.",
                    "Add gasoline to the vehicle and note its fuel level.",
                    "Check remaining petrol and refuel the car at the pump.",
                    "Read the dashboard fuel gauge before filling the tank.",
                    "Use the gas pump to fill the vehicle's nearly empty tank.",
                ]
                theme = themes[counts[outcome] - 1]
                answer = {"summary": theme, "observations": [theme]}
                if outcome == "incorrect" and counts[outcome] == 1:
                    return response(json.dumps(answer) + ")", payload["max_tokens"])
            elif meta.get("format_stage") == "audit":
                self.assertNotIn("answer_key", prompt)
                answer = {"supported": "false" if truncate_proposal else False, "reason": "Fixture verdict."}
            elif meta.get("format_stage") == "merge":
                self.assertIn('"proposed_content"', prompt)
                self.assertEqual([m["role"] for m in payload["messages"]], ["system", "user"])
                answer = {"proposed_content": "# Frozen offline fixture\n", "confidence": 1}
                return response(json.dumps(answer).replace(r"\n", "\n"), payload["max_tokens"])
            else:
                if truncate_proposal and not counts.get("truncated"):
                    counts["truncated"] = True
                    return response("", payload["max_tokens"], closed=False)
                answer = {"theme": "Offline fixture", "suggested_edit": "Review visible fields.",
                          "reinforce": ["Review visible fields."], "soften": []}
            return response(json.dumps(answer), payload["max_tokens"])
        return transport

    def test_only_public_training_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = mail_fixture(Path(tmp), instances=("MX01", "MX02"))
            adapter = MailAdapter(data)
            exported = inputs(adapter, "MX01")
            rewards = json.loads(exported["binary_rewards.json"])
            traces = [json.loads(line) for line in exported["traces.jsonl"].splitlines()]
            self.assertEqual(set(rewards), {r["trace_id"] for r in traces})
            self.assertEqual(len(rewards), 20)
            self.assertEqual(sum(rewards.values()), 10)
            self.assertEqual(set(rewards) & set(json.loads(inputs(adapter, "MX02")["binary_rewards.json"])), set())
            for trace in traces:
                observation, submission, feedback = [json.loads(s["output_text"]) for s in trace["spans"]]
                self.assertIn("email", observation["initial_observation"])
                self.assertIn("action", submission["submission"])
                self.assertEqual(feedback, {"environment_feedback": {"label_correct": rewards[trace["trace_id"]],
                                                                     "task_success": rewards[trace["trace_id"]]}})

    def test_partial_format_is_reported_after_successful_scoring(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adapter = MailAdapter(mail_fixture(root / "data"))
            runtime = root / "runtime.json"
            save(runtime, {"upstream": tmp, "cache_dir": tmp, "python": "fixture",
                           "embedding_model": "fixture", "embedding_base_url": "fixture"})
            run = Pipeline(adapter, root / "run", Settings(), lambda _: 17,
                           self.fixture_transport({}, truncate_proposal=True), conditions=["skillrefiner"])
            run.refiner = SkillRefiner(runtime)
            folder = run.out / "conditions/skillrefiner/instances/MX01/refinement"
            cluster = {"cluster_id": 2, "polarity": "negative", "cluster_trace_ids": ["MX01/H02"]}
            calls = [("proposal", "Propose an edit.", {**cluster, "cluster_id": 1, "cluster_trace_ids": ["MX01/H04"]}),
                     ("proposal", "Propose an edit.", cluster),
                     ("audit", "You are auditing a proposed skill edit using the failing traces this was inferred from.", cluster),
                     ("merge", 'Return "proposed_content".', {})]
            child = MagicMock()
            child.stdout = (json.dumps({"kind": "completion", "format_stage": stage, **meta,
                                        "messages": [{"role": "user", "content": msg}]}) for stage, msg, meta in calls)
            child.stdin = io.StringIO()

            def finish():
                skipped, proposal, audit, merge = map(json.loads, child.stdin.getvalue().splitlines())
                self.assertIn("format_error", skipped)
                self.assertIn("suggested_edit", json.loads(proposal["text"]))
                self.assertIn("format_error", audit)
                save(folder / "official/combined/proposed_skill.md", json.loads(merge["text"])["proposed_content"])
                return 0

            child.wait.side_effect = finish
            with patch.object(run.refiner, "check"), patch("subprocess.Popen") as popen:
                popen.return_value.__enter__.return_value = child
                metrics = run.run()["MX01"]["skillrefiner"]
            self.assertEqual((metrics["status"], metrics["refinement_format_status"], metrics["total"]),
                             ("complete", "partial", 3))
            audit = json.loads((folder / "JSON_FORMAT.json").read_bytes())
            self.assertEqual([r.get("effect") for r in audit["records"]],
                             ["proposal_skipped", None, "proposal_kept_unverified", None])
            aggregate = json.loads((run.out / "AGGREGATE.json").read_bytes())
            self.assertEqual(aggregate["skillrefiner"]["partial_format_instances"], ["MX01"])
            frozen = json.loads((folder / "FROZEN.json").read_bytes())
            self.assertEqual(frozen["summary_prompt"], single_summary.PROFILE)
            self.assertEqual(frozen["refinement_prompt"], refinement.PROFILE)
            self.assertEqual(frozen["refinement_family"], "boolean")
            save(folder / "FROZEN.json", {**frozen, "refinement_prompt": refinement.UPSTREAM})
            with self.assertRaisesRegex(ValueError, "Inconsistent SkillRefiner refinement_prompt"):
                load_skill(folder, adapter, "MX01")
            for name in ("run.json", "FROZEN.json"):
                path = folder / name
                archived = json.loads(path.read_bytes())
                del archived["refinement_prompt"], archived["refinement_family"]
                save(path, archived)
            self.assertEqual(load_skill(folder, adapter, "MX01"), "# Frozen offline fixture\n")
            for name in ("run.json", "FROZEN.json"):
                path = folder / name
                archived = json.loads(path.read_bytes())
                archived["protocol"] = QWEN_CONTEXT_V4
                archived.pop("format_counts", None)
                archived.pop("format_status", None)
                save(path, archived)
            self.assertEqual(load_skill(folder, adapter, "MX01", expected_protocol=(QWEN_CONTEXT_V4, PROTOCOL)),
                             (folder / "SKILL.md").read_bytes().decode())
            with self.assertRaisesRegex(ValueError, "Expected SkillRefiner protocol"):
                load_skill(folder, adapter, "MX01", expected_protocol=PROTOCOL)

    @unittest.skipUnless(os.environ.get("BENCH_TEST_SKILLREFINER"), "Opt-in installed worker and CPU embedding")
    def test_official_refinement_and_replay(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            adapter = MailAdapter(mail_fixture(root / "fixture"))
            counts = {"correct": 0, "incorrect": 0}
            transport = self.fixture_transport(counts, truncate_proposal=True)

            run = Pipeline(adapter, root / "run", Settings(), lambda _: 17, transport,
                           conditions=["seed_only", "skillrefiner"])
            metrics = run.run()
            self.assertEqual(counts, {"correct": 10, "incorrect": 10, "truncated": True})
            self.assertEqual(metrics["MX01"]["skillrefiner"]["status"], "complete")
            self.assertEqual(json.loads((run.out / "AUDIT.json").read_bytes())["cases_replayed"], 6)
            folder = run.out / "conditions/skillrefiner/instances/MX01/refinement"
            audit = json.loads((folder / "JSON_FORMAT.json").read_bytes())
            self.assertEqual(audit["counts"]["summary"], {"valid": 19, "repaired": 1, "rejected": 0})
            self.assertEqual(audit["counts"]["merge"], {"valid": 0, "repaired": 1, "rejected": 0})
            self.assertEqual(audit["counts"]["proposal"]["rejected"], 1)
            self.assertGreater(audit["counts"]["audit"]["rejected"], 0)
            self.assertEqual(set(audit["counts"]), {"summary", "merge", "proposal", "audit"})
            self.assertEqual(len(audit["records"]), sum(r["endpoint"] == "extraction" for r in run.model.calls))
            for record in audit["records"]:
                if record["format_stage"] in ("proposal", "audit"):
                    self.assertIsInstance(record["cluster_id"], int)
                    self.assertTrue(record["cluster_trace_ids"])
                    self.assertIn(record["polarity"], ("positive", "negative"))
            rejected = [r for r in audit["records"] if r["status"] == "rejected"]
            self.assertEqual({r["effect"] for r in rejected}, {"proposal_skipped", "proposal_kept_unverified"})
            frozen = json.loads((folder / "FROZEN.json").read_bytes())
            self.assertEqual(frozen["format_counts"], audit["counts"])
            self.assertEqual(metrics["MX01"]["skillrefiner"]["refinement_format_status"], "partial")
            self.assertEqual(json.loads((run.out / "AGGREGATE.json").read_bytes())
                             ["skillrefiner"]["partial_format_instances"], ["MX01"])
            self.assertEqual(len({r["trace_id"] for r in audit["records"] if r["format_stage"] == "summary"}), 20)
            summaries = list((folder / "official/summaries").rglob("summary.json"))
            self.assertEqual(len(summaries), 20)
            for path in summaries:
                item = json.loads(path.read_bytes())
                self.assertEqual(item["observations"], [item["summary"]])
            if frozen["refinement_prompt"] == refinement.PROFILE:
                for record in audit["records"]:
                    path = run.out / record["call"] / "request.json"
                    messages = json.loads(path.read_bytes())["messages"]
                    stage = record["format_stage"]
                    if stage == "summary":
                        continue
                    text = messages[-1]["content"]
                    self.assertIn("excludes only that label", text)
                    if stage == "proposal":
                        field = "reinforce" if record["polarity"] == "positive" else "soften"
                        self.assertIn(f'"{field}"', text)
                    elif stage == "audit":
                        self.assertIn("without identifying a cause", text)
                    elif stage == "merge":
                        for summary in summaries:
                            self.assertIn(json.loads(summary.read_bytes())["trace_id"], text)
            runtime = SkillRefiner().runtime
            env = dict(os.environ, PYTHONPATH=os.pathsep.join(
                str(p) for p in (runtime["upstream"], runtime.get("packages")) if p),
                NUMBA_CACHE_DIR=str(Path(runtime["cache_dir"]) / "numba"), NUMBA_NUM_THREADS="1",
                OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", LITELLM_LOCAL_MODEL_COST_MAP="True")
            helper = Path(__file__).resolve().with_name("_test_skillrefiner_reference.py")
            subprocess.run([runtime["python"], "-B", helper, run.out, folder, root / "reference"],
                           env=env, check=True)
            self.assertEqual(load_skill(folder, adapter, "MX01"), "# Frozen offline fixture\n")
            (folder / "SKILL.md").write_text("modified", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_skill(folder, adapter, "MX01")

    @unittest.skipUnless(os.environ.get("BENCH_TEST_SKILLREFINER"), "Opt-in installed checkout benchmark and worker")
    def test_checkout_frozen_skill_and_scoring(self):
        from .bool_protocol import allowed_labels
        from order_checkout_env.run_trace2skill import CheckoutEvidence, DATA_DIR, PROFILE
        from order_checkout_env.run_mail_style import cases
        from order_checkout_env.mail_style import score_submission

        adapter = CheckoutEvidence(PROFILE, DATA_DIR / "instances")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            counts = {"correct": 0, "incorrect": 0}
            model = RecordedModel(root, Settings(), lambda _: 17, self.fixture_transport(counts))
            skill = SkillRefiner().extract(adapter, "OD01", root / "instances/OD01", model)
            self.assertEqual(counts, {"correct": 10, "incorrect": 10})
            dropped, = (root / "instances/OD01/official").rglob("rejected_cluster_proposals.json")
            self.assertIn("Fixture verdict.", dropped.read_text())
            args = SimpleNamespace(store="OD01", case=None, condition="skillrefiner", source=root, show=True)
            seen = set()
            for _, case, episode, messages in cases(args):
                current = json.loads(messages[1]["content"])
                self.assertEqual(current["reference_context"], {"kind": "skill", "content": skill})
                options = episode.observation()["options"]
                self.assertIn(allowed_labels(options), messages[0]["content"])
                answer = {"label": options[0]}
                grade = score_submission(episode, SimpleNamespace(final=json.dumps(answer), closed=True, finish="stop"))
                self.assertTrue(grade["valid"])
                self.assertIs(type(grade["correct"]), bool)
                seen.add(case)
            self.assertEqual(len(seen), 12)
            args.show = False
            with self.assertRaisesRegex(ValueError, "live evaluation"):
                next(cases(args))
