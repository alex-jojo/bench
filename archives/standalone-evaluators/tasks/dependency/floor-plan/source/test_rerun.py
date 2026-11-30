"""Regression checks for the historical dispatch, launch command and replay."""
import io
import json
from pathlib import Path
import signal
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError
from zipfile import ZipFile

from . import repro_service, rerun
from .repro_service import service_args


class CompleteStockTests(unittest.TestCase):
    def test_owned_service_starts_with_reference_flags_and_stops_after_client_error(self):
        process = Mock(pid=701)
        process.poll.return_value = None
        packages = rerun.SOURCE["packages"]
        torch = SimpleNamespace(__version__=rerun.SOURCE["torch_build"], version=SimpleNamespace(cuda="12.8"))
        source = dict(rerun.SOURCE, model_files_sha256={})
        with TemporaryDirectory() as directory:
            model = Path(directory).resolve()
            args = SimpleNamespace(gpu="0", port=None, model=model, attach_pid=None)
            endpoints = [{"data": [dict(id="Qwen3-4B", max_model_len=32768, root=str(model))]},
                         {"version": packages["vllm"]}]
            with (patch.dict(sys.modules, torch=torch),
                  patch.object(repro_service, "version", side_effect=packages.__getitem__),
                  patch.object(repro_service, "nvidia", side_effect=["GPU-test", "", "702", "test GPU"]),
                  patch.object(repro_service, "get_json", side_effect=endpoints),
                  patch.object(Path, "read_text", return_value="702"),
                  patch.object(repro_service.subprocess, "Popen", return_value=process) as start,
                  patch.object(repro_service.os, "killpg", create=True) as kill):
                with self.assertRaisesRegex(RuntimeError, "client interrupted"):
                    with repro_service.historical_service(args, rerun.PROFILE, source, model) as service:
                        self.assertFalse(service["attached"])
                        port = service["endpoint"].rsplit(":", 1)[1]
                        self.assertEqual(start.call_args.args[0][1:], service_args(rerun.PROFILE, model, port))
                        self.assertEqual(start.call_args.kwargs["env"]["CUDA_VISIBLE_DEVICES"], "GPU-test")
                        raise RuntimeError("client interrupted")
                kill.assert_called_once_with(process.pid, signal.SIGTERM)
                process.wait.assert_called_once()

    def test_launch_matches_the_captured_command(self):
        reference = rerun.SOURCE["reference_argv"]
        command = service_args(rerun.PROFILE, rerun.SOURCE["historical_model_directory"],
                               reference[reference.index("--port") + 1])
        self.assertEqual(command, reference)

    def test_complete_historical_replay(self):
        jobs = rerun.schedule()
        self.assertEqual(len(set(map(tuple, jobs))), 576)
        self.assertEqual(jobs[:2], [["original", "FP01", "given_rules", "T06"],
                                    ["next_action", "FP01", "given_rules", "T06"]])
        report = rerun.verify(jobs)
        self.assertEqual((report["requests"], report["responses"], report["graded"]), (2499, 2498, 575))
        self.assertEqual(list(report["errors"]), ["original/FP09/given_rules/T06"])

    def test_live_writer_and_http_error(self):
        with ZipFile(rerun.DATA / "reference.zip") as archive:
            record = json.loads(archive.read("episodes.jsonl").splitlines()[0])
        job = record["job"]
        turns = iter(record["turns"])

        def respond(request, timeout):
            turn = next(turns)
            self.assertEqual(rerun.digest(json.loads(request.data)), turn["request_sha256"])
            self.assertTrue(turn["closed"])
            raw = dict(choices=[dict(message=dict(content="</think>" + turn["final"]),
                                     finish_reason=turn["finish"])],
                       usage=dict(completion_tokens=turn["completion_tokens"]))
            return io.BytesIO(json.dumps(raw).encode())

        with TemporaryDirectory() as directory:
            dest = Path(directory)
            with patch.object(rerun.LOCAL_HTTP, "open", side_effect=respond):
                summary = rerun.evaluate([job], "http://127.0.0.1", dest)
            self.assertEqual(summary["graded"], 1)
            folder = dest / job[0] / "cases" / job[1] / job[2] / job[3]
            self.assertEqual(json.loads((folder / "grade.json").read_bytes()), record["grade"])
            calls = (dest / "dispatch.jsonl").read_text().splitlines()
            self.assertEqual([json.loads(x)["turn"] for x in calls], list(range(1, len(record["turns"]) + 1)))

        with TemporaryDirectory() as directory:
            error = HTTPError("http://127.0.0.1", 400, "Bad Request", {}, None)
            with patch.object(rerun.LOCAL_HTTP, "open", side_effect=error) as mock:
                summary = rerun.evaluate([job], "http://127.0.0.1", Path(directory))
            mock.assert_called_once()
            self.assertEqual(summary["graded"], 0)
            self.assertIn("400", summary["errors"]["/".join(job)])
