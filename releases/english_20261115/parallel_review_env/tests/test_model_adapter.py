"""Mock transport integration only. Never contacts a model or GPU service."""
from contextlib import redirect_stdout
from io import StringIO
import json
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from parallel_review_env import run_qwen as runner
from parallel_review_env.core import Session
from parallel_review_env.fixtures import example


def fake_health():
    return {"status": "ready", "model": "Qwen3-4B", "model_path": runner.MODEL_PATH,
            "physical_gpu_index": 2, "cuda_visible_devices": runner.GPU_UUID,
            "effective_top_k": 20, "dtype": "torch.bfloat16", "max_output_tokens": 8193,
            "max_model_len": 32768, "pid": 28449}


def raw_for(content):
    return {"model": "Qwen3-4B", "choices": [{"message": {"role": "assistant", "content": content}, "finish_reason": "stop"}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120},
            "local_runtime": {"physical_gpu_index": 2, "physical_gpu_uuid": runner.GPU_UUID,
                              "enable_thinking": True, "effective_top_k": 20, "max_output_tokens": 4096}}


def canned_calls():
    session = Session(example())
    app = session.initial()["application"]["application_id"]
    calls, seen = [], []
    for check in "ABDF":
        call = {"tool": "inspect", "arguments": {"application_id": app, "check_id": check}}
        seen.append(session.step(call["tool"], call["arguments"])["observation"])
        calls.append(call)
    calls.append({"tool": "submit_report", "arguments": {"application_id": app, "report": {
        "checks": [{k: obs[k] for k in ("check_id", "finding", "evidence_id")} for obs in seen],
        "decision": "request_changes"}}})
    return calls


class AdapterTests(unittest.TestCase):
    def setUp(self):
        directory = Path(os.environ.get("PR01_TEST_TMPDIR", Path(__file__).resolve().parents[2])).resolve()
        self.temp = tempfile.TemporaryDirectory(prefix=".pr01-adapter-", dir=directory)
        self.addCleanup(self.temp.cleanup)
        self.out = Path(self.temp.name) / "run"
        self.args = SimpleNamespace(out=self.out, example="account_issue", policy_mode="given", feedback=True, dry_run=False)
        self.posts = []

    def transport(self, path, request=None):
        if request is None:
            return 200, json.dumps(fake_health()).encode()
        self.posts.append(request)
        call = canned_calls()[len(self.posts)-1]
        return 200, json.dumps(raw_for("mock reasoning</think>" + json.dumps(call))).encode()

    def run_mock(self, transport=None):
        with redirect_stdout(StringIO()):
            runner.run(self.args, transport=transport or self.transport, token_counter=lambda msgs: 100,
                       guard=lambda health: {"offline_mock": True}, source="offline_mock_transport")

    def test_mock_closed_loop_and_offline_replay(self):
        self.run_mock()
        result = json.loads((self.out / "RESULT.json").read_bytes())
        self.assertTrue(result["task_success"])
        self.assertEqual(result["points"], 4)
        self.assertEqual(result["actual_model_calls"], 0)
        self.assertEqual(len(self.posts), 5)
        self.assertEqual([x["reward"] for x in result["steps"]], [1,1,1,1,0])
        self.assertIn("reward", self.posts[1]["messages"][-1]["content"])
        self.assertNotIn("mock reasoning", json.dumps(self.posts[-1]["messages"]))
        self.assertTrue((self.out / "ARCHIVE.json").exists())

    def test_dry_run_makes_no_model_requests(self):
        self.args.dry_run = True
        self.run_mock()
        self.assertEqual(self.posts, [])
        self.assertEqual(json.loads((self.out / "manifest.json").read_bytes())["source"], "prepared_no_inference")

    def test_uncertain_request_stops_without_retry(self):
        def failing(path, request=None):
            if request is None:
                return self.transport(path)
            self.posts.append(request)
            raise TimeoutError("offline simulated transport uncertainty")
        with self.assertRaises(TimeoutError):
            self.run_mock(failing)
        self.assertEqual(len(self.posts), 1)
        self.assertTrue((self.out / "FATAL.json").exists())
        self.assertFalse((self.out / "COMPLETE.json").exists())
        with self.assertRaises(FileExistsError):
            self.run_mock()
        self.assertEqual(len(self.posts), 1)

    def test_unclosed_thinking_never_executes_embedded_action(self):
        body = "<think>" + json.dumps(canned_calls()[0])
        def incomplete(path, request=None):
            if request is None:
                return self.transport(path)
            self.posts.append(request)
            return 200, json.dumps(raw_for(body)).encode()
        self.run_mock(incomplete)
        result = json.loads((self.out / "RESULT.json").read_bytes())
        self.assertEqual(result["points"], 0)
        self.assertEqual(result["unclosed_thinking"], 6)
        self.assertEqual(result["termination_reason"], "tool_call_budget_exhausted")
        self.assertTrue(all(x["call"] is None for x in result["steps"]))

    def test_parser_requires_one_exact_object_and_preserves_values(self):
        call = canned_calls()[0]
        for final in (json.dumps(call), "```json\n" + json.dumps(call) + "\n```"):
            self.assertEqual(runner.parse_output(raw_for("r</think>"+final))[2], call)
        for final in (json.dumps(call)+"}", json.dumps(call)+json.dumps(call), "prose "+json.dumps(call)):
            self.assertIsNone(runner.parse_output(raw_for("r</think>"+final))[2])

    def test_wrong_gpu_or_runtime_rejected(self):
        health = fake_health()
        health["physical_gpu_index"] = 8
        with self.assertRaises(ValueError):
            runner.validate_health(health)
        raw = raw_for("r</think>{}")
        raw["local_runtime"]["physical_gpu_uuid"] = "WRONG"
        with self.assertRaises(ValueError):
            runner.validate_response(raw, 100)

    def test_http_connection_closed_without_context_manager_support(self):
        class Connection:
            closed = False

            def __init__(self, *args, **kwargs):
                pass

            def request(self, *args, **kwargs):
                pass

            def getresponse(self):
                return SimpleNamespace(status=200, read=lambda: b'{"ok":true}')

            def close(self):
                Connection.closed = True

        with patch.object(runner.http.client, "HTTPConnection", Connection):
            self.assertEqual(runner.exchange("/health"), (200, b'{"ok":true}'))
        self.assertTrue(Connection.closed)


if __name__ == "__main__":
    unittest.main(verbosity=2)
