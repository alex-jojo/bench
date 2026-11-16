"""Offline twelve-case adapter check with fake responses; never uses HTTP/model APIs."""
import argparse
import contextlib
import io
import json
from pathlib import Path

from .dependency_identification import execute_with_context
from .run_qwen import run, GPU_UUID
from .serve import load_session


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise FileExistsError("preserve previous offline checks")
    args.out.mkdir(parents=True)
    questions = [json.loads(x) for x in (args.data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    policy = json.loads((args.data / "private/RECOVERED_WORKFLOW.json").read_text(encoding="utf-8"))
    health = {"physical_gpu_index": 8, "cuda_visible_devices": GPU_UUID,
              "model": "Qwen3-4B", "max_model_len": 32768}
    results = []
    expected_calls = [7, 6, 5, 4, 3, 2, 4, 3, 4, 3, 3, 2]
    for q, cost in zip(questions, expected_calls):
        session = execute_with_context(load_session(args.data, case=q["id"]), policy)
        queue = [e["action"] for e in session.events]
        index = 0

        def fake_response(url, payload, timeout):
            nonlocal index
            action = queue[index]
            index += 1
            # Explicit stub, not invented model reasoning or inference.
            return {"choices": [{"message": {"content": json.dumps({"action": {
                "name": action["tool"], "arguments": action["arguments"]}})},
                "finish_reason": "stop"}], "usage": {"prompt_tokens": 100, "completion_tokens": 30}}

        opts = argparse.Namespace(data=args.data, out=args.out / q["id"], case=q["id"],
            training=False, feedback=False, thinking=True, dry_run=False,
            base_url="http://unused.invalid/v1", max_tokens=4096, timeout=600, profile="dataset")
        with contextlib.redirect_stdout(io.StringIO()):
            summary = run(opts, complete=fake_response, health_reader=lambda _: health,
                          token_counter=lambda _: 100, source="test_stub_no_model")
        assert summary["source"] == "test_stub_no_model" and summary["model_calls"] == 0
        assert summary["task_success"] and summary["points"] == 7
        assert index == summary["environment_turns"] == cost
        assert summary["earned_points"] == summary["required_new_points"] == 7 - summary["initial_points"]
        manifest = json.loads((opts.out / "manifest.json").read_text(encoding="utf-8"))
        assert manifest["initial_points"] == summary["initial_points"]
        assert set(manifest["enabled_tools"]) == session.enabled_tools
        events = json.loads((opts.out / "environment_events_author.json").read_text(encoding="utf-8"))
        assert sum(e["reward"] for e in events) == summary["earned_points"]
        assert events[-1]["progress"] == 1 and events[-1]["cumulative_reward"] == summary["earned_points"]
        for path in (opts.out / "steps").glob("*/observation_sent_to_model.json"):
            visible = json.loads(path.read_text(encoding="utf-8"))
            assert not {"reward", "cumulative_reward", "progress", "task_success"} & visible.keys()
        initial = json.loads((opts.out / "initial_messages.json").read_text(encoding="utf-8"))
        assert q["task"]["initial_records"] == json.loads(initial[1]["content"].removeprefix("Initial observation: "))["task"]["initial_records"]
        results.append({"id": q["id"], "calls": cost, "initial_points": summary["initial_points"],
                        "new_points": summary["earned_points"], "total_points": summary["points"]})
    assert len(results) == 12
    report = {"passed": True, "source": "test_stub_no_model", "cases": results,
              "HTTP_calls": 0, "model_calls": 0, "initial_points_not_new_reward": True,
              "disabled_tools_respected": True, "test_feedback_hidden": True}
    (args.out / "CHECKS.json").write_bytes((json.dumps(report, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    print(json.dumps({"passed": True, "offline_stub_cases": 12, "HTTP_calls": 0, "model_calls": 0}))


if __name__ == "__main__":
    main()
