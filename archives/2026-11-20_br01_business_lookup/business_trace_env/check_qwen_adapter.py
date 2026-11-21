"""Offline integration checks with explicitly labeled stubs; no HTTP/model calls."""
import argparse
import copy
import json
from pathlib import Path

from .reference import execute
from .run_qwen import run, split_output, GPU_UUID, ACTION_PARSER_VERSION
from .serve import PROFILES, load_session


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--profile", choices=PROFILES, default="dataset")
    parser.add_argument("--out", type=Path, required=True)
    opts = parser.parse_args()
    if opts.out.exists():
        raise FileExistsError("choose a fresh check directory")
    opts.out.mkdir(parents=True)
    health = {"physical_gpu_index": 8, "cuda_visible_devices": GPU_UUID, "model": "Qwen3-4B", "max_model_len": 16384}

    def args(name, dry=False):
        return argparse.Namespace(data=opts.data, out=opts.out / name, training=True, feedback=False,
                                  case="Q01", thinking=True, dry_run=dry, base_url="http://127.0.0.1:18008/v1",
                                  max_tokens=4096, timeout=600, profile=opts.profile)

    reference = execute(load_session(opts.data, training=True, profile=opts.profile))
    queue = [e["action"] for e in reference.events]
    calls = []

    def complete(url, payload, timeout):
        calls.append(payload)
        i = len(calls) - 1
        assert payload["chat_template_kwargs"]["enable_thinking"] is True
        if i == 0:
            assert reference.gold["email"] not in json.dumps(payload, ensure_ascii=False)
        # Earlier native reasoning must not enter next-turn model context.
        assert "OFFLINE_REASONING_MARKER" not in json.dumps(payload)
        return {"choices": [{"message": {"content": '<think>OFFLINE_REASONING_MARKER</think>' + json.dumps({"thought": "offline stub", "action": {"name": queue[i]["tool"], "arguments": queue[i]["arguments"]}})}, "finish_reason": "stop"}], "usage": {"completion_tokens": 80}}

    summary = run(args("complete_stub"), complete=complete, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert summary["task_success"] and summary["responses_received"] == len(queue) == 7
    assert summary["model_calls"] == 0 and summary["points"] == len(reference.scorer.milestones)
    given_args = args("given_rules_stub")
    given_args.given_rules = Path(__file__).parent / "policies/br01_given_process_v1.md"
    calls.clear()
    given = run(given_args, complete=complete, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert given["task_success"] and given["condition"] == "given_rules" and given["model_calls"] == 0
    rules = given_args.given_rules.read_text(encoding="utf-8")
    initial = json.loads((given_args.out / "initial_messages.json").read_text(encoding="utf-8"))
    assert rules in initial[0]["content"] and "No reference workflow" not in initial[0]["content"]
    assert (given_args.out / "frozen_given_rules.md").read_text(encoding="utf-8") == rules
    repaired_calls = []
    valid_submit = json.dumps({"thought": "offline stub", "action": {"name": "submit_answer", "arguments": {"answer": {k: reference.gold[k] for k in ['order_id','warehouse_id','person_id','email']}}}})

    def malformed_then_valid(url, payload, timeout):
        repaired_calls.append(payload)
        if len(repaired_calls) == 1:
            content = valid_submit + " {}"  # Multiple JSON objects remain a hard error.
        else:
            obs = json.loads(payload["messages"][-1]["content"].removeprefix("Observation："))
            assert obs["observation"]["error"] == "invalid_json"
            assert "Extra characters" in obs["observation"]["message"]
            assert "reward" not in obs and "unknown tool" not in json.dumps(obs)
            content = valid_submit
        return {"choices": [{"message": {"content": "<think>offline reasoning</think>" + content}, "finish_reason": "stop"}], "usage": {"completion_tokens": 80}}

    corrected = run(args("format_feedback_stub"), complete=malformed_then_valid, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert corrected["model_calls"] == 0 and corrected["responses_received"] == 2 and corrected["submitted"]
    first = json.loads((opts.out / "format_feedback_stub/steps/01/environment_event_author.json").read_text(encoding="utf-8"))
    assert first["reward"] == 0 and first["remaining_calls"] == 31 and not first["done"]

    tolerant_calls = []

    def tolerant_complete(url, payload, timeout):
        i = len(tolerant_calls)
        tolerant_calls.append(copy.deepcopy(payload))
        content = json.dumps({"action": {"name": queue[i]["tool"], "arguments": queue[i]["arguments"]}}) + "}"
        return {"choices": [{"message": {"content": "<think>OFFLINE_REASONING_MARKER</think>" + content}, "finish_reason": "stop"}], "usage": {"completion_tokens": 80}}

    tolerant = run(args("tolerant_stub"), complete=tolerant_complete, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert tolerant["model_calls"] == 0 and tolerant["task_success"] and tolerant["environment_turns"] == 7
    assert tolerant["accepted_with_tolerance"] == tolerant["trailing_brace_normalizations"] == tolerant["optional_thought_omissions"] == 7
    for i in range(1,8):
        step = opts.out / "tolerant_stub/steps" / f"{i:02d}"
        parsed = json.loads((step / "decision_parse.json").read_text(encoding="utf-8"))
        assert parsed["accepted"] and parsed["ignored_trailing_text"] == "}" and parsed["missing_optional_thought"]
        assert parsed["decision"]["action"] == {"name": queue[i-1]["tool"], "arguments": queue[i-1]["arguments"]}
        raw = json.loads((step / "raw_response.json").read_text(encoding="utf-8"))
        assert raw["choices"][0]["message"]["content"].endswith("}")
        assert "thought" not in parsed["decision"]
    assert (opts.out / "tolerant_stub/steps/01/separated_final_answer.txt").read_text(encoding="utf-8") in tolerant_calls[1]["messages"][-2]["content"]

    def forbidden(*unused):
        raise AssertionError("dry run attempted inference")

    dry = run(args("dry_stub", True), complete=forbidden, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert dry["completion_requests_attempted"] == 0 and dry["model_calls"] == 0

    def truncated(*unused):
        return {"choices": [{"message": {"content": '<think>incomplete reasoning; {"action":{"name":"submit_answer"}}'}, "finish_reason": "length"}], "usage": {"completion_tokens": 4096}}

    incomplete = run(args("incomplete_stub"), complete=truncated, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert incomplete["stop_reason"] == "incomplete_native_thinking_no_action"
    assert incomplete["environment_turns"] == 0 and not incomplete["submitted"]
    assert (opts.out / "incomplete_stub/steps/01/native_thinking_incomplete.txt").exists()
    attempted = []

    def failure(*unused):
        attempted.append(1)
        raise TimeoutError("offline timeout")

    failed = run(args("api_failure_stub"), complete=failure, health_reader=lambda _: health, token_counter=lambda _: 100, source="test_stub_no_model")
    assert len(attempted) == 1 and failed["responses_received"] == 0 and failed["environment_turns"] == 0
    literal = '{"thought":"literal <think> in final JSON", "action":{"name":"x","arguments":{}}}'
    assert split_output({"content": literal}, True, "stop") == ("", literal, False)
    report = {"passed": True, "actual_model_calls": 0, "HTTP_calls": 0, "stub_reference_completed": True,
              "reasoning_final_separation": True, "no_reasoning_in_next_turn_context": True,
              "dry_run_no_inference": True, "unclosed_reasoning_no_fabricated_action": True,
              "api_failure_not_retried": True, "given_rules_frozen_and_in_prompt": True,
              "explicit_unrecoverable_format_error_then_model_correction": True,
              "action_parser_version": ACTION_PARSER_VERSION, "optional_thought_and_trailing_brace_integration": True,
              "normalization_logged_without_parameter_or_answer_changes": True,
              "multiple_actions_not_repaired": True}
    (opts.out / "CHECKS.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report))


if __name__ == "__main__":
    main()
