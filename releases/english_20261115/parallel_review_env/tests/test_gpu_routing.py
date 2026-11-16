"""GPU6 routing checks use mock responses only; GPU2 defaults stay intact."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest

from parallel_review_env.build_test12 import build
from parallel_review_env.core import Session
from parallel_review_env.fixtures import example
from parallel_review_env.run_qwen import GPU_TARGETS, run, validate_health, validate_response
from parallel_review_env.run_test12 import run_batch
from parallel_review_env.tests.test_model_adapter import fake_health, raw_for


def health6():
    h = fake_health()
    h.update(physical_gpu_index=6, cuda_visible_devices=GPU_TARGETS[6]["uuid"], pid=3689775, max_output_tokens=8192)
    return h


def raw6(content):
    r = raw_for(content)
    r["local_runtime"].update(physical_gpu_index=6, physical_gpu_uuid=GPU_TARGETS[6]["uuid"])
    return r


class RoutingTests(unittest.TestCase):
    def setUp(self):
        root = Path(os.environ.get("PR01_TEST_TMPDIR", Path(__file__).resolve().parents[2])).resolve()
        self.temp = tempfile.TemporaryDirectory(prefix=".pr01-gpu6-", dir=root)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_explicit_gpu6_health_and_response_validation(self):
        validate_health(fake_health())
        validate_health(health6(), gpu_index=6)
        validate_response(raw6("r</think>{}"), 100, gpu_index=6)
        with self.assertRaises(ValueError):
            validate_health(health6())
        with self.assertRaises(ValueError):
            validate_response(raw6("r</think>{}"), 100)

    def test_seven_call_gpu6_mock_run_and_frozen_replay(self):
        session = Session(example(), budget=12)
        app = session.initial()["application"]["application_id"]
        calls, seen, posted = [], {}, []
        for c in "ABCDEF":
            call = {"tool": "inspect", "arguments": {"application_id": app, "check_id": c}}
            seen[c] = session.step(call["tool"], call["arguments"])["observation"]
            calls.append(call)
        calls.append({"tool": "submit_report", "arguments": {"application_id": app, "report": {
            "checks": [{k: seen[c][k] for k in ("check_id", "finding", "evidence_id")} for c in "ABDF"],
            "decision": "request_changes"}}})
        def transport(path, request=None):
            if request is None:
                return 200, json.dumps(health6()).encode()
            posted.append(request)
            return 200, json.dumps(raw6("offline mock</think>" + json.dumps(calls[len(posted)-1]))).encode()
        args = SimpleNamespace(out=self.root / "run", example="account_issue", policy_mode="given",
                               feedback=False, dry_run=False, max_steps=12, gpu=6, allow_shared_gpu=True)
        with redirect_stdout(StringIO()):
            run(args, transport=transport, guard=lambda h: {"mock": True}, token_counter=lambda msgs: 100,
                source="offline_mock_transport")
        manifest = json.loads((args.out / "manifest.json").read_bytes())
        result = json.loads((args.out / "RESULT.json").read_bytes())
        self.assertEqual(manifest["physical_gpu_index"], 6)
        self.assertEqual(manifest["gpu_uuid"], GPU_TARGETS[6]["uuid"])
        self.assertIn(":18006/", manifest["endpoint"])
        self.assertTrue(manifest["allow_shared_gpu"])
        self.assertTrue(result["task_success"])
        self.assertEqual(result["calls"], 7)
        self.assertEqual(len(posted), 7)

    def test_gpu6_batch_preflight_does_not_post_to_service(self):
        data = build(self.root / "data")
        args = SimpleNamespace(data=data, out=self.root / "preflight", dry_run=True,
                               max_steps=12, gpu=6, allow_shared_gpu=True)
        def transport(path, payload=None):
            self.assertIsNone(payload)
            return 200, json.dumps(health6()).encode()
        run_batch(args, transport=transport, guard=lambda h: {"mock": True},
                  token_counter=lambda msgs: 100, source="offline_mock_transport")
        manifest = json.loads((args.out / "manifest.json").read_bytes())
        self.assertEqual(manifest["physical_gpu_index"], 6)
        self.assertEqual(manifest["tool_call_budget"], 12)
        self.assertEqual(manifest["maximum_actual_model_calls"], 144)


if __name__ == "__main__":
    unittest.main(verbosity=2)
