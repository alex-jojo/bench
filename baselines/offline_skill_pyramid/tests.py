"""CPU controls using synthetic files and the real pinned native builder."""
import errno
import json
import os
from pathlib import Path
import socket
import tempfile
import time
import unittest
from unittest.mock import patch

from .core import ENVIRONMENTS, digest, inspect, prepare, read, sha, tree, upstream, verify_prepared, wrap, write
from .bridge import NativeModel, consolidate_group, select_groups


def raw_response(final, finish="stop", closed=True):
    return {"model": "Qwen3-4B", "choices": [{"message": {"content": "<think>OFFLINE_ONLY" +
             ("</think>" + final if closed else "unfinished")}, "finish_reason": finish}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 30, "total_tokens": 130}}


class OfflineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.native = os.environ.get("OFFLINE_PYRAMID_UPSTREAM", str(Path(__file__).resolve().parents[2] / "baselines/upstream/skill_pyramid"))
        cls.api = upstream(cls.native)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=os.environ.get("OFFLINE_PYRAMID_TEST_TMPDIR"))
        self.root = Path(self.temp.name).resolve()
        self.net = patch.object(socket, "create_connection", side_effect=AssertionError("NO NETWORK IN CPU CONTROLS"))
        self.net.start()

    def tearDown(self):
        self.net.stop()
        # NFS can report ENOTEMPTY just after unlinking a native creation output.
        for attempt in range(5):
            try:
                self.temp.cleanup()
                break
            except OSError as error:
                if error.errno != errno.ENOTEMPTY or attempt == 4:
                    raise
                time.sleep(0.2 * (attempt + 1))

    def source(self, env="mail_mixed", iid=None):
        prefix, trace, folder = ENVIRONMENTS[env]
        iid = iid or prefix + "01"
        run = self.root / "runs" / env / iid
        base = run / "conditions/qwen_twenty/instances" / iid
        parts = []
        for i in range(1, 21):
            ident = f"{trace}{i:02d}"
            final = "\n\n```markdown\n# OFFLINE_ONLY reusable procedure\nPreserve the original decision evidence — " + ident + ".\n```\n"
            parts.append((ident, final))
            write(base / folder / (ident + ".md"), final)
            call = run / "calls" / f"{i:06d}"
            md = {"condition": "qwen_twenty", "instance": iid, "endpoint": "extraction",
                  "phase": "induction" if env == "workflow_dependency" else "induction/" + ident}
            if env == "workflow_dependency": md["trace"] = ident
            write(call / "CALL_STATE.json", {"metadata": md, "attempt": 1, "source": "actual_model_api",
                "status": "response_saved", "thinking_closed": True, "finish_reason": "stop", "output_budget": 16384})
            # Synthetic CPU fixture; the actual_model_api value tests validation of historical schema,
            # never represents an actual model request made by this test.
            write(call / "raw_response.json", raw_response(final))
            write(call / "final.txt", final)
        if env == "workflow_dependency":
            joined = "\n\n".join("## Training record " + ident + "\n" + text for ident, text in parts)
            marker = {"sha256": digest(joined.encode()), "parts": [
                {"trace": ident, "sha256": digest(text.encode()), "bytes": len(text.encode())} for ident, text in parts]}
            write(base / "SKILL_INDEX.json", marker)
        else:
            from skill_experiments.pipeline import concatenate
            joined = concatenate(parts)
            write(base / "FROZEN.json", {"sha256": digest(joined.encode()), "bytes": len(joined.encode()), "manual_edits": False})
        write(base / "SKILL.md", joined)
        write(run / ("CONFIG.json" if env == "workflow_dependency" else "manifest.json"),
              {"environment": env, "instances": [iid], "prompt_profile": "OFFLINE_ONLY"})
        # Deliberately unusable author/test/trajectory files: importer must not load these.
        for f in (run / "private/policy.json", run / "training/trajectories.jsonl", run / "tests/answers.json"):
            write(f, b"NOT JSON - AUTHOR_ONLY_SECRET_MUST_NOT_ENTER_MODEL")
        return {"environment": env, "instance": iid, "source_run": str(run),
                "version": "OFFLINE_ONLY", "current_environment_compatible": True}

    def plan(self, specs):
        return {"schema": "offline_skill_pyramid_sources_v1", "upstream": self.native, "sources": specs}

    def test_relative_plan_and_relocated_prepared_directory(self):
        spec = self.source()
        plan_dir = self.root / "config"
        original_run = Path(spec["source_run"])
        plan = self.plan([{**spec, "source_run": os.path.relpath(original_run, plan_dir)}])
        plan["upstream"] = os.path.relpath(self.native, plan_dir)
        path = plan_dir / "sources.json"
        write(path, plan)
        out = self.root / "prepared"
        prepare(path, out)
        receipt = read(out / "PREPARED.json")
        self.assertFalse(Path(receipt["upstream"]).is_absolute())
        self.assertFalse(Path(receipt["groups"][0]["source_run"]).is_absolute())
        moved = self.root.with_name(self.root.name + "-moved")
        self.root.rename(moved)
        try:
            verified = verify_prepared(moved / "prepared")
            self.assertEqual(Path(verified["upstream"]), Path(self.native).resolve())
            self.assertEqual(Path(verified["groups"][0]["source_run"]), moved / original_run.relative_to(self.root))
        finally:
            moved.rename(self.root)

    def test_four_formats_and_instance_isolation_preserve_full_originals(self):
        specs = [self.source(env) for env in ENVIRONMENTS]
        specs.append(self.source("mail_mixed", "MX02"))
        before = tree(self.root / "runs")
        out = self.root / "prepared"
        receipt = prepare(self.plan(specs), out)
        self.assertEqual([g["status"] for g in receipt["groups"]], ["ready"] * 5)
        for group in receipt["groups"]:
            base = out / group["group_path"]
            originals = list((base / "originals").glob("*.md"))
            self.assertEqual(len(originals), 20)
            for original in originals:
                wrapped = base / "collection/L0" / original.stem / "SKILL.md"
                self.assertTrue(wrapped.read_bytes().endswith(original.read_bytes()))
                self.assertNotIn(b"AUTHOR_ONLY_SECRET", wrapped.read_bytes())
        self.assertEqual(before, tree(self.root / "runs"))
        verify_prepared(out)
        with self.assertRaises(ValueError): prepare(self.plan(specs), out)
        original.write_bytes(b"tamper")
        with self.assertRaises(ValueError): verify_prepared(out)

    def test_rejects_changed_first_final_even_with_updated_combined_marker(self):
        spec = self.source()
        run = Path(spec["source_run"])
        write(run / "calls/000001/final.txt", "changed")
        with self.assertRaisesRegex(ValueError, "first raw final"): inspect(spec)

    def test_no_partial_set_or_cross_instance_substitution(self):
        spec = self.source()
        p = Path(spec["source_run"]) / "conditions/qwen_twenty/instances/MX01/individual_skills/H20.md"
        p.unlink()
        self.source("mail_mixed", "MX02")
        receipt = prepare(self.plan([spec]), self.root / "prepared")
        self.assertEqual(receipt["groups"][0]["status"], "unavailable")
        self.assertFalse((self.root / "prepared/groups/mail_mixed/MX01").exists())

    def test_incomplete_duplicate_and_legacy_controls(self):
        spec = self.source()
        state = Path(spec["source_run"]) / "calls/000001/CALL_STATE.json"
        data = read(state); data["thinking_closed"] = False; write(state, data)
        with self.assertRaisesRegex(ValueError, "complete first"): inspect(spec)
        data["thinking_closed"] = True; write(state, data)
        write(state.parent.parent / "000099/CALL_STATE.json", data)
        with self.assertRaisesRegex(ValueError, "Multiple saved"): inspect(spec)
        with self.assertRaisesRegex(ValueError, "Duplicate"): prepare(self.plan([spec, spec]), self.root / "duplicate")
        receipt = {"groups": [{"key": "workflow_dependency/W12", "status": "ready_legacy"}]}
        self.assertEqual(select_groups(receipt), [])
        with self.assertRaises(ValueError): select_groups(receipt, ["workflow_dependency/W12"])
        self.assertEqual(len(select_groups(receipt, include_legacy=True)), 1)

    def model(self, output, final=None):
        from skill_experiments.model import RecordedModel, Settings
        self.payloads = []
        def transport(payload, metadata):
            self.payloads.append(payload)
            if final is not None:
                return raw_response(final, finish="length", closed=False)
            if "RELATION ANALYZER SYSTEM PROMPT" in payload["messages"][0]["content"]:
                content = "ASSIGNMENT: UPWARD_ABSTRACT_INDUCTION\nABSTRACT_PATTERN: common-workflow\nREASON: OFFLINE_ONLY\nEND"
            else:
                content = "name: common-workflow\ndescription: Reuse a shared procedure.\n\n# Common workflow\nApply the original instance-local procedure.\n"
            return raw_response(content)
        recorded = RecordedModel(output, Settings(), lambda messages: 100, transport, actual=False)
        return NativeModel(recorded, {"instance": "MX01", "condition": "skill_pyramid_offline"}, lambda: None, 100,
                           public_rules="Fixture public task rules.")

    def test_real_native_builder_prompts_and_complete_context_without_online_creation(self):
        spec = self.source()
        prepared, output = self.root / "prepared", self.root / "built"
        receipt = prepare(self.plan([spec]), prepared)
        before = tree(prepared)
        model = self.model(output)
        result = consolidate_group(self.api, self.native, prepared, receipt["groups"][0], output, model, max_rounds=1)
        self.assertGreaterEqual(result["group_relation"]["final_skill_count"], 20)
        self.assertGreaterEqual(len(self.payloads), 2)
        from skill_pyramid.prompts.loader import load_prompt
        self.assertTrue(self.payloads[0]["messages"][0]["content"].endswith(load_prompt("relation_analyzer.md")))
        self.assertTrue(self.payloads[1]["messages"][0]["content"].endswith(load_prompt("relation_builder.md")))
        for payload in self.payloads:
            self.assertIn("Fixture public task rules.", payload["messages"][0]["content"])
            self.assertEqual(payload["max_tokens"], 16384)
            self.assertTrue(payload["chat_template_kwargs"]["enable_thinking"])
            self.assertNotIn("AUTHOR_ONLY_SECRET", json.dumps(payload))
            self.assertNotIn("SKILL CREATOR SYSTEM PROMPT", json.dumps(payload))
        self.assertEqual(tree(prepared), before)
        frozen = read(output / "FROZEN.json")
        self.assertEqual(frozen["context_sha256"], sha(output / "CONTEXT.txt"))
        self.assertEqual(frozen["pyramid_hashes"], tree(output / "pyramid"))
        context = (output / "CONTEXT.txt").read_text()
        for p in frozen["files"]: self.assertIn(p, context)

    def test_merge_only_rewrites_the_two_named_seeds(self):
        from .bridge import MERGE_FIX_COMMIT
        prepared, output = self.root / "prepared", self.root / "built"
        group, = prepare(self.plan([self.source()]), prepared)["groups"]
        model = self.model(output)
        requested = ["mail-mixed-mx01-h03", "mail-mixed-mx01-h08"]
        decision = ("ASSIGNMENT: DOWNWARD_ATOMIC_EXTRACTION\nRELATION_TYPE: MERGE\nSKILLS: "
                    + ", ".join(requested) + "\nEND")
        with patch.object(model, "generate", side_effect=[
            decision, "name: merged-evidence\ndescription: Combined evidence.\n\n# Merged evidence\nCheck both."
        ]) as generate:
            consolidate_group(self.api, self.native, prepared, group, output, model, max_rounds=1)
        result = read(output / "NATIVE_RESULT.json")
        self.assertEqual(result["implementation"]["merge_backport_commit"], MERGE_FIX_COMMIT)
        report = result["group_relation"]
        action, = report["rounds"][0]["actions"]
        self.assertEqual(len(action["skills"]), 20)
        self.assertEqual(action["requested"], requested)
        self.assertEqual(action["selected"], ["h03", "h08"])
        self.assertEqual(action["dropped"], action["selected"])
        self.assertEqual(report["final_skill_count"], 19)
        self.assertEqual(len(read(output / "FROZEN.json")["files"]), 19)
        builder_prompt = generate.call_args.args[0]
        for ident in ("H03", "H08"):
            self.assertIn("decision evidence — " + ident, builder_prompt)
        self.assertNotIn("decision evidence — H01", builder_prompt)

    def test_current_mail_native_creation_and_grading_for_both_seed_sources(self):
        from skill_experiments.adapters import MailAdapter
        from skill_experiments.pipeline_test_support import mail_fixture
        from skill_experiments.model import Settings
        from .mail import evaluate_group
        adapter = MailAdapter(mail_fixture(self.root / "data", questions=2))
        prepared = self.root / "prepared"
        group, = prepare(self.plan([self.source()]), prepared)["groups"]
        class Transport:
            endpoints = {}
            def __call__(self, payload, md):
                phase = md["phase"]
                if phase == "test":
                    text = json.dumps({"thought": "OFFLINE_ONLY", "action": {"name": "submit_priority",
                        "arguments": {"email_id": md["case"], "priority": "P1"}}})
                elif phase.startswith("seed/"):
                    text = ("NAME: offline-lesson\nDESCRIPTION: OFFLINE_ONLY\nCONTENT:\n"
                            "## Caution\nCheck the observed evidence.\n## Cause\nUnverified assumption.\nEND")
                elif phase.endswith("relation_analyzer"):
                    text = "ASSIGNMENT: NONE\nREASON: OFFLINE_ONLY\nEND"
                elif phase.endswith("FRAMEWORK_CONSTRUCTION"):
                    text = "STAGE: FRAMEWORK_CONSTRUCTION\nNAME: mail-fixture\nHIGH_LEVEL_LOGIC: Check the email.\nEND"
                else:
                    text = "NAME: mail-fixture\nDESCRIPTION: OFFLINE_ONLY\nCONTENT:\n# Mail fixture\nCheck the current email.\nEND"
                return raw_response(text)
        for source in (prepared, None):
            out = self.root / ("qwen20" if source else "optimizer")
            metrics = evaluate_group(self.api, self.native, adapter, source, group, out, Settings(),
                                     lambda _: 100, Transport(), actual=False)
            self.assertEqual((metrics["total"], metrics["correct"], metrics["test_model_calls"]), (2, 2, 2))
            calls = read(out / "CALL_LEDGER.json")
            for ident in ("T01", "T02"):
                self.assertEqual([c["phase"] for c in calls if c.get("case") == ident],
                                 ["create/FRAMEWORK_CONSTRUCTION", "create/DETAIL_INSTANTIATION", "test"])
                self.assertNotIn("correct_label", str(read(out / "cases" / ident / "CREATION_INPUT.json")))
            if source is None:
                self.assertEqual(sum(read(p)["success"] for p in (out / "seeds/inputs").glob("*.json")), 10)

    def test_incomplete_and_oversize_never_dispatch_again(self):
        model = self.model(self.root / "incomplete", final="incomplete")
        with self.assertRaises(Exception): model.generate("request")
        with self.assertRaises(Exception): model.generate("another request")
        self.assertEqual(len(self.payloads), 1)
        model = self.model(self.root / "oversize")
        model.recorded.counter = lambda messages: 32768
        with self.assertRaises(Exception): model.generate("too long")
        self.assertEqual(self.payloads, [])


if __name__ == "__main__":
    unittest.main()
