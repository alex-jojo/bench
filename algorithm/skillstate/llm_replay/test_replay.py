"""Exercise the direct verdict contract and its synthesis entry point offline."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from ..python_replay.bucket_skills import build_tasks
from ..python_replay.effect_buckets import group
from ..python_replay.public_steps import extract_steps
from .l2_refinement import restore_exact_events, support_regressions
from .replay import historical_evidence, literal_mismatch, summarize, verify
from .synthesize_skills import run_instance


def rule(rid, tool="pack"):
    return {"id": rid, "when": "Gift wrap is requested.", "event": {"tool": tool},
            "result": {"fixed": {"reward": {"kind": "feedback", "value": 1}}},
            "overrides": [], "supporting_buckets": ["GB01-001"], "contrast_buckets": []}


def answer(rid, label):
    return {"rule_id": rid, "verdict": label, "reason": "The recorded receipt supplies the evidence."}


def review(data, scope="supported"):
    return dict(checks=dict.fromkeys(data["records"], "consistent"),
                scope=scope, reason="The observation is limited to the cited record.")


def finding(payload, verdict, applies="yes"):
    record = payload["record"]
    event_key = next(iter(record["event"]))
    effect = {"support": "match", "conflict": "contradiction", "unknown": "unknown"}[verdict]
    observed_key = next(iter(record["observed"]), None)
    return {"rule_id": payload["rule"]["rule_id"], "applies": applies,
            "applies_evidence": ["/event/" + event_key], "applies_reason": "Compared the event and pre-action facts.",
            "effect": effect, "effect_evidence": ["/observed/" + observed_key] if observed_key else [],
            "effect_reason": "Compared the prediction with the recorded outcome."}


class Model:
    settings = SimpleNamespace(context_window=32768, extraction_tokens=4096)

    def __init__(self, callback):
        self.callback = callback

    def counter(self, prompt):
        return len(json.dumps(prompt)) // 4

    def generate(self, prompt, budget, metadata, **kwargs):
        payload = json.loads(prompt[-1]["content"].split("\n\nCorrect the previous validation error")[0].rsplit("\n\n", 1)[1])
        result = self.callback(payload, metadata)
        return SimpleNamespace(skill=lambda: result if isinstance(result, str) else json.dumps(result))


class ReplayTests(unittest.TestCase):
    def test_citations_are_constrained_to_the_triple_and_exhaustion_is_pair_local(self):
        base = {"condition": {"opening": {"initial": {"order": {"birthday": False}}},
                              "a/b~c": [0, None]}, "effect": {},
                "source": {"case": "H1", "event": {"tool": "pack"}, "feedback": {"reward": 0}}}
        records = [{**base, "record_id": name} for name in ("bad", "good")]
        calls = []

        class Judge(Model):
            def generate(self, prompt, budget, metadata, *, response_format):
                properties = response_format["json_schema"]["schema"]["properties"]
                pre = properties["applies_evidence"]["items"]["enum"]
                post = properties["effect_evidence"]["items"]["enum"]
                calls.append((metadata["record_id"], pre, post))
                return super().generate(prompt, budget, metadata)

        def judge(payload, metadata):
            reply = finding(payload, "support")
            reply["applies_evidence"] = ["/condition/opening/initial/order/birthday"]
            reply["effect_evidence"] = ["/observed/feedback/reward"]
            if metadata["record_id"] == "bad":
                reply["applies_evidence"] = ["/condition/initial/order/birthday"]
            return reply

        with tempfile.TemporaryDirectory() as tmp:
            args = ("", {"rules": [rule("r")]}, records)
            report = verify(*args, lambda _: Judge(judge), Path(tmp), "GB03", 2, prefilter=True)
            self.assertCountEqual([rid for rid, _, _ in calls], ["bad"] * 3 + ["good"])
            for _, pre, post in calls:
                self.assertIn("/condition/opening/initial/order/birthday", pre)
                self.assertIn("/condition/a~1b~0c/0", pre)
                self.assertNotIn("/condition/a~1b~0c/1", pre)
                self.assertNotIn("/condition/initial/order/birthday", pre)
                self.assertNotIn("/observed/feedback/reward", pre)
                self.assertIn("/observed/feedback/reward", post)
            self.assertEqual(report["counts"], {"support": 1, "conflict": 0, "unknown": 1})
            pair, = report["records"][0]["assessments"]
            self.assertIn("Evidence citation failed", pair["reason"])
            errors = [json.loads(p.read_bytes()) for p in Path(tmp).rglob("error.json")]
            self.assertEqual(sum(e.get("resolution") == "unverified_evidence" for e in errors), 1)
            self.assertEqual(report, verify(*args, self.fail, Path(tmp), "GB03", 1, prefilter=True))

    def test_applicable_submit_cannot_use_an_employee_flag_as_outcome_evidence(self):
        record = {'record_id': 'R08/step/4', 'condition': {'normally_remote': True}, 'effect': {},
                  'source': {'case': 'R08', 'event': {'tool': 'submit'}, 'observations': {'final_draft': ['a', 'b', 'f']}}}
        proposed = {**rule('005', 'submit'), 'when': 'Always',
                    'result': {'derive': 'Submission adds a, b, x and y.'}}
        replies = []
        def judge(payload, _):
            a = finding(payload, 'support')
            a['applies_evidence'] = ['/event/tool']
            replies.append(a)
            if len(replies) == 1:
                a['effect_evidence'] = ['/condition/normally_remote']
            elif len(replies) == 2:
                a['effect_evidence'] = ['/observed/observations/unseen']
            else:
                a.update(effect='contradiction', effect_evidence=['/observed/observations/final_draft'],
                         effect_reason='The final draft lacks both x and y.')
            return a

        with tempfile.TemporaryDirectory() as tmp:
            report = verify('', {'rules': [proposed]}, [record], lambda _: Model(judge),
                            Path(tmp), 'OL01', 1, prefilter=True)
            self.assertEqual(len(replies), 3)
            pair, = report['records'][0]['assessments']
            self.assertEqual((pair['applies'], pair['effect'], pair['verdict']), ('yes', 'contradiction', 'conflict'))
            self.assertEqual(pair['effect_evidence'], ['/observed/observations/final_draft'])

    def test_prefilter_skips_only_definite_mismatches_and_resumes(self):
        def pack(item):
            return {"tool": "pack", "arguments": {"item": item}}

        record = {"record_id": "H1", "source": {"case": "H1", "event": pack("d"), "feedback": {"reward": 0}},
                  "condition": {}, "effect": {}}
        rules = [{**rule(rid), "event": pack(item)} for rid, item in (("A", "e"), ("B", "d"), ("C", "*"))]
        calls = []

        def reply(payload, metadata):
            calls.append(metadata["rule_id"])
            return finding(payload, "conflict")

        with tempfile.TemporaryDirectory() as tmp:
            args = ("", {"rules": rules}, [record])
            folder = Path(tmp)
            report = verify(*args, lambda _: Model(reply), folder, "GB01", 2, prefilter=True)
            self.assertCountEqual(calls, ["B", "C"])
            self.assertEqual(report["replay_pairs"], {"total": 3, "prefiltered_unknown": 1, "model_pairs": 2})
            self.assertEqual(report["records"][0]["assessments"][0]["source"], "literal_event_prefilter")
            self.assertEqual(report["rule_counts"]["A"]["unknown"], 1)
            self.assertEqual(report["counts"]["conflict"], 1)
            self.assertEqual(report, verify(*args, self.fail, folder, "GB01", 1, prefilter=True))
        for scope in (pack("*"), pack("$item"), pack(None), pack(["e"]), pack(True), pack("d"),
                      {"tool": "pack", "arguments": {"absent": "anything"}}):
            self.assertIsNone(literal_mismatch(scope, record))
        self.assertIsNone(literal_mismatch(pack("e"), {**record, "task_event": pack("abstract")}))

    def test_event_policy_executes_overrides_and_preserves_pair_verdicts(self):
        rules = [{**rule("R1"), "overrides": ["R2"]}, rule("R2")]
        row = {"record_id": "H1", "source": {"case": "H1", "event": {"tool": "pack"}},
               "condition": {"gift_wrap": True, "fragile": True}, "effect": {}}
        row["source"]["outcome"] = {"reward": 1}
        rules[1].update(when="Fragile is true.", result={"fixed": {"reward": {"kind": "feedback", "value": 0}}})
        def run(policy, judgments):
            def judge(payload, metadata):
                rid = metadata["rule_id"]
                applies, verdict = judgments[rid]
                return finding(payload, verdict, applies)
            with tempfile.TemporaryDirectory() as tmp:
                return verify("", {"rules": policy}, [row], lambda _: Model(judge), Path(tmp), "GB01", 2,
                              prefilter=True)

        for applies, verdict, expected, blockers in [
                ("yes", "support", "support", ["R1"]), ("no", "unknown", "conflict", []),
                ("unknown", "unknown", "unknown", []), ("yes", "unknown", "unknown", ["R1"])]:
            with self.subTest(applies=applies, verdict=verdict):
                report = run(rules, {"R1": (applies, verdict), "R2": ("yes", "conflict")})
                self.assertEqual(report["counts"][expected], 1)
                self.assertEqual(report["rule_counts"]["R2"]["conflict"], 1)
                self.assertEqual(report["records"][0]["assessments"][1]["overridden_by"], blockers)
        chain = [rules[0], {**rules[1], "overrides": ["R3"]}, rule("R3")]
        report = run(chain, {"R1": ("yes", "support"), "R2": ("no", "unknown"), "R3": ("yes", "conflict")})
        self.assertEqual(report["counts"]["support"], 1)
        self.assertEqual(report["records"][0]["assessments"][2]["overridden_by"], ["R1"])
        with self.assertRaisesRegex(ValueError, "Only applies=yes"):
            run(rules, {"R1": ("no", "support"), "R2": ("yes", "conflict")})

    def test_single_label_record_requires_an_unambiguous_choice(self):
        row = {"record_id": "H1", "condition": {"x": True}, "effect": {},
               "source": {"case": "H1", "event": {"submitted": "A"}, "outcome": {"correct": True}}}
        for label, applies, verdict, higher, expected in [
                ("B", "unknown", "unknown", None, "unknown"),
                ("B", "no", "unknown", None, "support"),
                ("B", "yes", "conflict", None, "conflict"),
                ("A", "unknown", "unknown", None, "support"),
                ("A", "unknown", "unknown", "R2", "support"),
                ("B", "unknown", "unknown", "R1", "support"),
                ("B", "unknown", "unknown", "R2", "unknown")]:
            with self.subTest(label=label, applies=applies, higher=higher), tempfile.TemporaryDirectory() as tmp:
                rules = [{"id": rid, "event": {"submitted": "*"}, "when": when,
                          "result": {"choose": choice}, "overrides": [other] if higher == rid else []}
                         for rid, when, choice, other in [("R1", "X holds.", "A", "R2"),
                                                          ("R2", "Y holds.", label, "R1")]]
                calls = []

                def judge(payload, metadata):
                    rid = metadata["rule_id"]
                    calls.append(rid)
                    condition, decision = ("yes", "support") if rid == "R1" else (applies, verdict)
                    return finding(payload, decision, condition)

                report = verify("", {"rules": rules}, [row], lambda _: Model(judge), Path(tmp),
                                "case", 1, prefilter=True)
                self.assertEqual(calls, ["R1", "R2"])
                self.assertEqual(report["rule_counts"]["R1"]["support"], 1)
                self.assertEqual(report["rule_counts"]["R2"][verdict], 1)
                self.assertEqual(report["records"][0]["verdict"], expected)
                self.assertEqual(report["counts"][expected], 1)

    def test_public_semantic_buckets_through_fresh_l1_and_direct_replay(self):
        source = list(extract_steps("multi_select", "OL01", "H1", {
            "work_order": {"reference": {"contact": "Ann"}},
            "step/1": {"action": {"tool": "write_section", "arguments": {
                "section": "b", "fields": {"contact": "Ann"}}}, "reward": 1}}))
        data = group(source)
        bucket, = build_tasks(data, "OL01")
        candidate = {**rule("R1"), "event": bucket["event"], "when": "The contact matches the reference.",
                     "result": {"fixed": bucket["effect"]}, "supporting_buckets": [bucket["id"]]}

        def reply(payload, metadata):
            if metadata["phase"] == "bucket_skill":
                return {"skill": "The recorded contact matched the reference."}
            if metadata["phase"] == "l1_review":
                return review(payload)
            if metadata["phase"] == "propose":
                return {"rules": [candidate], "unresolved": []}
            history = payload["record"]
            self.assertEqual(history["task_event"], bucket["event"])
            self.assertEqual(history["event"]["arguments"]["fields"]["contact"], "Ann")
            self.assertEqual(history["observed"]["feedback"]["reward"], 1)
            self.assertEqual(payload["rule"]["outcome"], candidate["result"])
            return answer("R1", "support")

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            args = SimpleNamespace(buckets=root / "buckets.json", output=root, l1_root=None,
                                   workers=1, gpu=0, max_reflections=0)
            args.buckets.write_text(json.dumps(data))
            inputs = SimpleNamespace(family="multi_select", pyramid_context="Public writing task",
                                     training=lambda _: ["H1"], training_id=str)
            run_instance(inputs, "OL01", args, lambda _: Model(reply))
            folder = root / "L2" / "multi_select" / "OL01"
            receipt = json.loads((folder / "refinement.json").read_bytes())["l1_verification"]
            self.assertEqual((receipt["passed"], receipt["max_rewrites"]), (1, 3))
            report = json.loads((folder / "round-0" / "verification.json").read_bytes())
            self.assertEqual(report["rule_counts"]["R1"], {"support": 1, "conflict": 0, "unknown": 0})

    def test_all_pairs_and_resume_through_synthesis(self):
        source = {"instance": "GB01", "case": "H1", "action_id": "step/1", "condition": {"gift_wrap": True},
                  "event": {"tool": "pack"}, "outcome": {"reward": 1}, "refs": {}, "missing_outcome_fields": []}
        data = group([source, {**source, "action_id": "step/2", "event": {"tool": "second_action"}}])
        rows = [{"bucket": bucket,
                 "skill": f"The {bucket['event']['tool']} action earned one point.", "condition_ids": []}
                for bucket in build_tasks(data, "GB01")]
        calls = []
        policy = {"rules": [rule("R1"), {**rule("R2", "second_action"), "supporting_buckets": ["GB01-002"]}],
                  "unresolved": []}

        def reply(payload, metadata):
            calls.append(metadata["phase"])
            if metadata["phase"] in {"propose", "reflection"}:
                cards = payload["buckets"] if metadata["phase"] == "propose" else payload["l1_cards"]
                self.assertEqual({c["bucket_id"]: c["skill"] for c in cards},
                                 {r["bucket"]["id"]: r["skill"] for r in rows})
            if metadata["phase"] == "propose":
                return policy
            if metadata["phase"] == "reflection":
                self.assertEqual(payload["rule_counts"]["R2"], {"support": 0, "conflict": 1, "unknown": 1})
                self.assertTrue(payload["trajectories"])
                return {"rules": [rule("R1")], "unresolved": []}
            history, candidate = payload["record"], payload["rule"]
            self.assertEqual(history["observed"]["outcome"], {"reward": 1})
            self.assertEqual(history["condition"], source["condition"])
            self.assertEqual(candidate["outcome"], rule("R1")["result"])
            # Deliberately return conflict for the matching R2 despite reward=1.
            # A Python outcome comparator would silently turn it into support.
            label = "unknown"
            if candidate["event"] == history["event"]:
                label = "conflict" if candidate["rule_id"] == "R2" else "support"
            return answer(candidate["rule_id"], label)

        inputs = SimpleNamespace(family="multi_select", pyramid_context="Public instructions",
                                 induction_messages=lambda *args: [{"content": "The original public trajectory."}])
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            args = SimpleNamespace(buckets=root / "buckets.json", l1_root=root / "l1", output=root / "result",
                                   workers=2, max_reflections=1, verify_l1="off")
            args.buckets.write_text(json.dumps(data))
            (args.l1_root / "GB01").mkdir(parents=True)
            (args.l1_root / "GB01" / "skills.json").write_text(json.dumps(rows))
            run_instance(inputs, "GB01", args, lambda _: Model(reply))
            folder = args.output / "L2" / "GB01"
            report = json.loads((folder / "round-0" / "verification.json").read_bytes())
            self.assertEqual(calls.count("verification"), 6)
            self.assertEqual(report["rule_counts"]["R1"], {"support": 1, "conflict": 0, "unknown": 1})
            self.assertEqual(report["records"][1]["assessments"][1], answer("R2", "conflict"))
            self.assertEqual(json.loads((folder / "selection.json").read_bytes())["selected_round"], 1)
            self.assertIn("**R1**", (folder / "SKILL.md").read_text())
            run_instance(inputs, "GB01", args, lambda _: Model(self.fail))

    def test_direct_verdict_schema_survives_truncation_and_empty_json(self):
        formats = []
        replies = iter([("length", ""), ("stop", "{}"), ("stop", json.dumps(answer("R1", "support")))])

        class Judge:
            settings = Model.settings

            def generate(self, prompt, budget, metadata, *, response_format):
                formats.append(response_format)
                finish, text = next(replies)
                return SimpleNamespace(finish=finish, skill=lambda: text)

        record = {"record_id": "H1", "source": {"case": "H1", "event": {}}, "condition": {}, "effect": {}}
        with tempfile.TemporaryDirectory() as temp:
            report = verify("", {"rules": [rule("R1")]}, [record], lambda _: Judge(), Path(temp), "GB01", 1)
            self.assertEqual(report["counts"]["support"], 1)
        self.assertEqual(len(formats), 3)
        for fmt in formats:
            self.assertEqual(fmt["type"], "json_schema")
            schema = fmt["json_schema"]["schema"]
            self.assertEqual(set(schema["required"]), {"rule_id", "verdict", "reason"})
            self.assertFalse(schema["additionalProperties"])
            self.assertEqual(schema["properties"]["rule_id"], {"const": "R1"})
            self.assertEqual(set(schema["properties"]["verdict"]["enum"]), {"support", "conflict", "unknown"})
            self.assertEqual(schema["properties"]["reason"], {"type": "string", "minLength": 1})

    def test_invalid_answers_fail_without_counting_unknown(self):
        record = {"record_id": "H1", "source": {"case": "H1", "event": {}}, "condition": {}, "effect": {}}
        for bad in (answer("other", "support"), answer("R1", "yes"), {**answer("R1", "unknown"), "reason": " "}):
            with self.subTest(bad=bad), tempfile.TemporaryDirectory() as temp:
                folder = Path(temp)
                with self.assertRaisesRegex(ValueError, "schema mismatch"):
                    verify("", {"rules": [rule("R1")]}, [record], lambda _: Model(lambda *_: bad), folder, "GB01", 1)
                self.assertEqual(len(list(folder.rglob("error.json"))), 3)
                self.assertFalse(list(folder.rglob("result.json")))
                empty = verify("", {"rules": []}, [record], self.fail, folder, "GB01", 1)
                self.assertEqual(empty["counts"]["unknown"], 1)
                self.assertEqual(empty["rule_counts"], {})

    def test_public_and_legacy_evidence_stays_action_local(self):
        source = {"event": {"submitted": "A"}, "feedback": {"terminal.feedback": {"correct": False}},
                  "observations": {"message": "Try again"}, "after_state": {}, "state_diff": [],
                  "terminal_result": {"task_success": True, "later_step": 99}}
        record = {"source": source, "effect": {}, "task_event": {"submitted": "*"}, "condition": {"input": "x"}}
        evidence = historical_evidence(record)
        self.assertEqual(evidence["event"], {"submitted": "A"})
        self.assertEqual(evidence["task_event"], record["task_event"])
        self.assertEqual(evidence["observed"]["feedback"], source["feedback"])
        self.assertEqual(evidence["observed"]["observations"], source["observations"])
        self.assertNotIn("task_success", json.dumps(evidence))
        record["effect"] = {"terminal_result": {"kind": "terminal_feedback", "value": {"task_success": True}}}
        self.assertEqual(historical_evidence(record)["observed"]["terminal_feedback"], {"task_success": True})
        self.assertNotIn("later_step", json.dumps(historical_evidence(record)))

    def test_hybrid_restores_complete_rule_columns(self):
        rules = [rule("R1"), {**rule("R2", "seal"), "supporting_buckets": ["GB01-002"]}]
        cards = [{"bucket_id": r["supporting_buckets"][0], "event": r["event"], "effect": r["result"]["fixed"]}
                 for r in rules]
        records = [{"record_id": str(i), "source": {"event": r["event"]}, "bucket_id": c["bucket_id"]}
                   for i, (r, c) in enumerate(zip(rules, cards))]

        def candidate(n, labels):
            pairs = {str(i): [answer(r["id"], verdict) for r, verdict in zip(rules, row)]
                     for i, row in enumerate(labels)}
            report = summarize(records, ["R1", "R2"], pairs)
            return {"round": n, "policy": {"rules": rules, "unresolved": []}, "report": report}

        old = candidate(0, [("support", "unknown"), ("unknown", "unknown")])
        new = candidate(1, [("conflict", "unknown"), ("unknown", "support")])
        new["regressions"] = support_regressions(old, new)
        hybrid = restore_exact_events(old, new, cards, records)
        self.assertEqual(hybrid["report"]["counts"]["support"], 2)
        for counts in hybrid["report"]["rule_counts"].values():
            self.assertEqual(counts, {"support": 1, "conflict": 0, "unknown": 1})
