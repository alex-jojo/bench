"""One real Qwen ReAct episode; --dry-run prepares the request without inference."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

from .core import public_event
from .serve import DEFAULT_DATA, PROFILES, load_session
from .catalog import LEGACY_CONTRACT

GPU_UUID = "GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8"
LEGACY_PARSER_VERSION = "strict_thought_v1"
ACTION_PARSER_VERSION = "optional_thought_trailing_braces_v1"
SYSTEM = (
    "You are a business lookup agent. Choose the next tool and arguments using the current task and tool observations. "
    "Return exactly one JSON object per turn: "
    '{"thought":"brief description of the next step","action":{"name":"tool_name","arguments":{}}}. '
    "The thought field is optional. The action must include name and arguments. "
    "Use only the listed tools. Never invent tool results. IDs must come from the task or previous observations. "
    "Finish with submit_answer. Submission ends the episode. If a tool returns an error, use its feedback to choose the next step."
)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def split_output(message, thinking, finish_reason):
    content = message.get("content") or ""
    if not isinstance(content, str):
        raise ValueError("model content must be text")
    if "</think>" in content:
        reasoning, final = content.rsplit("</think>", 1)
        return reasoning.split("<think>", 1)[-1].strip(), final.strip(), False
    if "<think>" in content and not content.lstrip().startswith(("{", "```")):
        return content.split("<think>", 1)[-1], "", True
    separate = message.get("reasoning_content") or ""
    if not isinstance(separate, str):
        raise ValueError("reasoning_content must be text")
    if thinking and not content.strip() and separate:
        return separate, "", True
    if thinking and finish_reason == "length" and not content.lstrip().startswith(("{", "```")):
        return separate or content, "", True
    return separate, content.strip(), False


def _unique_object(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("duplicate JSON key: " + key)
        obj[key] = value
    return obj


def _invalid_constant(value):
    raise ValueError("invalid JSON constant: " + value)


def _decode_decision(final, parser_version):
    text = final.strip()
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
    ignored = ""
    if parser_version == LEGACY_PARSER_VERSION:
        obj = json.loads(text)
        if not isinstance(obj, dict) or set(obj) != {"thought", "action"}:
            raise ValueError("expected exactly thought and action")
    elif parser_version == ACTION_PARSER_VERSION:
        decoder = json.JSONDecoder(object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
        obj, end = decoder.raw_decode(text)
        suffix = text[end:]
        if suffix.strip():
            # Never search inside prose, complete a partial object, or pick among actions.
            if not re.fullmatch(r"\s*}(?:\s*})*\s*", suffix):
                raise json.JSONDecodeError("Extra data", text, end)
            ignored = suffix
        if not isinstance(obj, dict) or "action" not in obj or set(obj) - {"thought", "action"}:
            raise ValueError("expected action and optional thought")
    else:
        raise ValueError("unsupported action parser version: " + str(parser_version))
    action = obj["action"]
    if ("thought" in obj and not isinstance(obj["thought"], str)) or not isinstance(action, dict) or set(action) != {"name", "arguments"}:
        raise ValueError("invalid decision structure")
    if not isinstance(action["name"], str) or not isinstance(action["arguments"], dict):
        raise ValueError("invalid action")
    return obj, ignored


def parse_decision(final, parser_version=ACTION_PARSER_VERSION):
    return _decode_decision(final, parser_version)[0]


def parse_decision_record(final, parser_version=ACTION_PARSER_VERSION):
    """Format-only interpretation; never reads a task, world, gold answer or tool result."""
    record = {"parser_version": parser_version, "raw_final_sha256": hashlib.sha256(final.encode("utf-8")).hexdigest()}
    try:
        obj, ignored = _decode_decision(final, parser_version)
    except (ValueError, TypeError, KeyError) as exc:
        return {**record, "accepted": False, "decision": None, "error": decision_error(exc),
                "error_message": str(exc), "accepted_with_tolerance": False,
                "missing_optional_thought": False, "ignored_trailing_text": "", "ignored_closing_braces": 0}
    return {**record, "accepted": True, "decision": obj, "error": None,
            "accepted_with_tolerance": bool(ignored) or "thought" not in obj,
            "missing_optional_thought": "thought" not in obj,
            "ignored_trailing_text": ignored, "ignored_closing_braces": ignored.count("}")}


def decision_error(exc):
    if isinstance(exc, json.JSONDecodeError):
        message = "JSON parsing failed: " + exc.msg
        if exc.msg == "Extra data":
            message += ". Extra characters remain after the complete JSON object. Check and correct the trailing braces or other content."
        return {"error": "invalid_json", "message": message,
                "line": exc.lineno, "column": exc.colno, "position": exc.pos,
                "hint": "The output has a formatting error rather than a tool-name error. No action was executed and the output was not repaired. Return a valid JSON object on the next turn."}
    return {"error": "invalid_decision_structure", "message": str(exc),
            "expected_format": {"thought": "brief explanation", "action": {"name": "tool_name", "arguments": {}}}}


def service_health(base_url):
    url = base_url.rstrip("/").removesuffix("/v1") + "/health"
    with urllib.request.urlopen(url, timeout=8) as response:
        return json.load(response)


def completion(url, payload, timeout):
    headers = {"Content-Type": "application/json"}
    key = os.environ.get("MAILBENCH_API_KEY", "")
    if key:
        headers["Authorization"] = "Bearer " + key
    req = urllib.request.Request(url, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), headers=headers, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return json.load(response)


def run(args, complete=completion, health_reader=service_health, token_counter=None, source="actual_model_api"):
    if args.feedback and not args.training:
        raise ValueError("test episodes cannot expose process feedback")
    if args.max_tokens < 1 or args.timeout < 1:
        raise ValueError("positive output budget and timeout required")
    if args.out.exists():
        raise FileExistsError("preserve prior outputs; choose a fresh --out directory")
    profile = getattr(args, "profile", "dataset")
    session = load_session(args.data, args.training, args.case, profile=profile)
    initial = session.initial(args.feedback)
    tools = initial.pop("tools")
    rules_path = getattr(args, "given_rules", None)
    rules = rules_path.read_text(encoding="utf-8-sig") if rules_path else ""
    if rules_path and not rules.strip():
        raise ValueError("given rules file is empty")
    condition = "given_rules" if rules else "no_skill"
    context = ("The following complete business rules are provided. No skill or historical examples are supplied.\n" + rules) if rules else "No reference workflow, skill or historical examples are supplied."
    messages = [{"role": "system", "content": SYSTEM + context + "\nPublic tool definitions:\n" + json.dumps(tools, ensure_ascii=False)},
                {"role": "user", "content": "Initial observation: " + json.dumps(initial, ensure_ascii=False)}]
    health = health_reader(args.base_url)
    if health.get("physical_gpu_index") != 8 or health.get("cuda_visible_devices") != GPU_UUID:
        raise ValueError("expected the existing physical GPU8 Qwen service")
    if health.get("model") != "Qwen3-4B":
        raise ValueError("expected Qwen3-4B")
    if token_counter is None:
        from transformers import AutoTokenizer
        tokenizer = AutoTokenizer.from_pretrained(health["model_path"], local_files_only=True, trust_remote_code=False)
        token_counter = lambda msgs: len(tokenizer.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, enable_thinking=args.thinking))
    args.out.mkdir(parents=True)
    write(args.out / "model_service_health.json", health)
    write(args.out / "initial_messages.json", messages)
    if rules:
        (args.out / "frozen_given_rules.md").write_text(rules, encoding="utf-8")
    code_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.glob("*.py")}
    manifest = {"source": "prepared_no_inference" if args.dry_run else source,
                "dataset": str(args.data.resolve()), "episode": "training" if args.training else args.case,
                "model": "Qwen3-4B", "enable_thinking": args.thinking, "temperature": 0.6, "top_p": 0.95,
                "backend_top_k": 20, "max_tokens": args.max_tokens, "seed": None,
                "tool_call_budget": session.budget, "feedback_to_model": args.feedback,
                "condition": condition, "given_rules_provided": bool(rules), "skill_provided": False, "examples_provided": False,
                "given_rules_sha256": hashlib.sha256(rules.encode("utf-8")).hexdigest() if rules else None,
                "reference_or_skill_or_examples_provided": bool(rules), "native_reasoning_in_next_turn_context": False,
                "api_retries": 0, "code_sha256": code_hashes,
                "progress_scheme": session.progress_scheme, "max_points": len(session.scorer.milestones)}
    manifest["format_feedback_version"] = "explicit_parser_error_v1"
    manifest["action_parser_version"] = ACTION_PARSER_VERSION
    if session.initial_achievements or "enabled_tools" in session.task:
        manifest.update(initial_points=len(session.initial_achievements),
                        required_new_points=len(session.scorer.milestones) - len(session.initial_achievements),
                        enabled_tools=sorted(session.enabled_tools))
    if profile != "dataset" or session.tool_contract != LEGACY_CONTRACT:
        manifest.update(environment_profile=profile, tool_contract=session.tool_contract)
    if args.training and (args.data / "public/training/tasks.json").exists():
        manifest["training_case"] = args.case
    write(args.out / "manifest.json", manifest)
    count = attempted = 0
    rows, stop_reason = [], "not_started"
    started = time.monotonic()
    def publish(status, **fields):
        write(args.out / "progress.json", {"status": status, "episode": manifest["episode"], "condition": condition,
              "environment_turns": len(session.events), "tool_call_budget": session.budget,
              "points": len(session.scorer.reached), "max_points": len(session.scorer.milestones), "model_requests_attempted": attempted,
              "responses_received": count, "elapsed_seconds": round(time.monotonic() - started, 1), **fields})
    publish("ready")
    try:
        for index in range(1, session.budget + 1):
            prompt_tokens = token_counter(messages)
            if prompt_tokens + args.max_tokens > health["max_model_len"]:
                stop_reason = "context_budget_exhausted_without_truncation"
                break
            payload = {"model": "Qwen3-4B", "messages": messages, "temperature": 0.6, "top_p": 0.95,
                       "max_tokens": args.max_tokens, "stream": False,
                       "chat_template_kwargs": {"enable_thinking": args.thinking}}
            step_dir = args.out / "steps" / f"{index:02d}"
            write(step_dir / "request.json", payload)
            write(step_dir / "CALL_STATE.json", {"status": "prepared_not_sent", "prompt_tokens": prompt_tokens})
            if args.dry_run:
                stop_reason = "dry_run_no_inference"
                break
            write(step_dir / "CALL_STATE.json", {"status": "started", "attempt": 1, "prompt_tokens": prompt_tokens})
            attempted += 1
            publish("waiting_model", current_step=index, prompt_tokens=prompt_tokens)
            try:
                response = complete(args.base_url.rstrip("/") + "/chat/completions", payload, args.timeout)
            except Exception as exc:
                write(step_dir / "CALL_STATE.json", {"status": "uncertain_api_failure_no_retry", "error_type": type(exc).__name__})
                stop_reason = "api_failure_no_retry"
                break
            count += 1
            write(step_dir / "raw_response.json", response)
            write(step_dir / "CALL_STATE.json", {"status": "response_saved", "attempt": 1})
            choice = response["choices"][0]
            reasoning, final, incomplete = split_output(choice["message"], args.thinking, choice.get("finish_reason"))
            (step_dir / "separated_reasoning.txt").write_text(reasoning, encoding="utf-8")
            (step_dir / "separated_final_answer.txt").write_text(final, encoding="utf-8")
            if incomplete:
                (step_dir / "native_thinking_incomplete.txt").write_text(reasoning, encoding="utf-8")
                stop_reason = "incomplete_native_thinking_no_action"
                rows.append({"step": index, "action": None, "incomplete_native_thinking": True, "usage": response.get("usage")})
                break
            parse_record = parse_decision_record(final)
            write(step_dir / "decision_parse.json", parse_record)
            decision, parse_error = parse_record["decision"], parse_record["error"]
            if decision:
                action = decision["action"]
                event = session.step(action["name"], action["arguments"])
            else:
                # Controller format error consumes one turn; it is not a model tool action.
                event = session.format_error(parse_error)
            observation = public_event(event, args.feedback)
            write(step_dir / "environment_event_author.json", event)
            write(step_dir / "observation_sent_to_model.json", observation)
            row = {"step": index, "thought": decision.get("thought") if decision else None,
                   "action": decision["action"] if decision else None, "controller_format_error": decision is None,
                   "decision_parse": parse_record,
                   "format_error_details": parse_error,
                   "observation": observation, "usage": response.get("usage"), "finish_reason": choice.get("finish_reason")}
            rows.append(row)
            write(args.out / "react_steps.json", rows)
            publish("tool_completed", current_step=index, last_tool=row["action"]["name"] if row["action"] else None)
            messages += [{"role": "assistant", "content": final},
                         {"role": "user", "content": "Observation：" + json.dumps(observation, ensure_ascii=False)}]
            print(json.dumps({"event": "step_complete", "step": index, "tool": row["action"]["name"] if row["action"] else None,
                              "remaining_calls": event["remaining_calls"], "done": session.done}), flush=True)
            if session.done:
                stop_reason = session.termination_reason
                break
    except Exception as exc:
        stop_reason = "runner_error_no_retry"
        write(args.out / "RUNNER_ERROR.json", {"error_type": type(exc).__name__})
    finally:
        summary = {"source": manifest["source"], "condition": condition, "dry_run": args.dry_run,
                   "completion_requests_attempted": attempted, "responses_received": count,
                   "model_calls": attempted if source == "actual_model_api" else 0,
                   "environment_turns": len(session.events), "submitted": session.termination_reason == "submitted",
                   "task_success": session.success is True, "points": len(session.scorer.reached),
                   "stop_reason": stop_reason, "elapsed_seconds": round(time.monotonic() - started, 3)}
        summary.update(action_parser_version=ACTION_PARSER_VERSION,
                       accepted_with_tolerance=sum(r.get("decision_parse", {}).get("accepted_with_tolerance", False) for r in rows),
                       trailing_brace_normalizations=sum(r.get("decision_parse", {}).get("ignored_closing_braces", 0) > 0 for r in rows),
                       optional_thought_omissions=sum(r.get("decision_parse", {}).get("missing_optional_thought", False) for r in rows))
        if session.initial_achievements or "enabled_tools" in session.task:
            summary.update(initial_points=len(session.initial_achievements),
                           earned_points=len(session.scorer.reached - session.initial_achievements),
                           required_new_points=len(session.scorer.milestones) - len(session.initial_achievements))
        write(args.out / "SUMMARY.json", summary)
        publish("complete" if session.done else "stopped", stop_reason=stop_reason, task_success=session.success is True)
        write(args.out / "react_steps.json", rows)
        write(args.out / "conversation.json", messages)
        write(args.out / "environment_events_author.json", session.events)
        lines = ["# Qwen business lookup trace", "", "source=" + manifest["source"], ""]
        for row in rows:
            lines += [f"## Step {row['step']}", "", "```json", json.dumps(row, ensure_ascii=False, indent=2), "```", ""]
        (args.out / "TRACE.md").write_text("\n".join(lines), encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--profile", choices=PROFILES, default="dataset")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--case", default="Q01")
    parser.add_argument("--training", action="store_true")
    parser.add_argument("--feedback", action="store_true")
    parser.add_argument("--given-rules", type=Path, help="supply and freeze a full reference process, no example records")
    parser.add_argument("--thinking", action=argparse.BooleanOptionalAction, default=True)
    parser.add_argument("--base-url", default="http://127.0.0.1:18008/v1")
    parser.add_argument("--max-tokens", type=int, default=4096)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args), ensure_ascii=False))


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
