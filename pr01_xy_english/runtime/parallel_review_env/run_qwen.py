"""One real GPU2 development episode. No synthetic trajectories or skill extraction."""
from __future__ import annotations

import argparse
import copy
from contextlib import closing
from functools import partial
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time
import traceback
from zipfile import ZIP_DEFLATED, ZipFile

from .core import BUDGET, Session
from .fixtures import example
from .serve import decode

GPU_UUID = "GPU-d8b6ef96-03d7-b75a-a2a1-a0f186c84073"
GPU_TARGETS = {
    2: {"uuid": GPU_UUID, "port": 18002, "argv": "serve_qwen3_gpu2_8193.py"},
    6: {"uuid": "GPU-d99127f6-763c-4d97-9405-e6028683bfe9", "port": 18006, "argv": "state_prediction_env.serve_gpu8"},
}
MODEL_PATH = "/media/chenzhipeng/cll/email_classification_env/models/Qwen3-4B"
POLICY = (
    "This environment integration run provides the complete rules explicitly and does not evaluate learning from experience.\n"
    "A (entity identity) and B (account ownership) apply to all applications.\n"
    "C (direct settlement documents) applies only to overseas applicants using direct settlement.\n"
    "D (platform payment authorization) applies only to overseas applicants using a platform.\n"
    "E (data processing terms) applies only when identifiable personal data is accessed. Anonymous aggregate data does not require it.\n"
    "F (onsite staff credentials) applies only when providing onsite services.\n"
    "X (document formatting) and Y (promotional materials) are outside the admission requirements.\n"
    "Complete all applicable checks. List only those checks and report the findings and evidence observed in this episode. "
    "If all applicable materials pass, submit approve. Otherwise submit request_changes. Complete the remaining applicable checks even after finding a defect."
)
SYSTEM = (
    "You are reviewing a supplier application. Choose the next step using the current task, any explicitly supplied rules and the tool observations. "
    "Return exactly one JSON object per turn in the form "
    '{"tool":"tool_name","arguments":{}}. '
    "Call one tool per turn. Use only the supplied tool names and arguments. Never invent results or evidence. "
    "Finish with submit_report. The budget of 6 calls includes submission. The tools may be used in any order.\n"
)
GENERATION = {"temperature": 0.6, "top_p": 0.95, "max_tokens": 4096,
              "stream": False, "chat_template_kwargs": {"enable_thinking": True}}


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temp.replace(path)


def exchange(path, payload=None, *, gpu_index=2):
    with closing(http.client.HTTPConnection("127.0.0.1", GPU_TARGETS[gpu_index]["port"], timeout=900 if payload else 10)) as connection:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8") if payload else None
        connection.request("POST" if payload else "GET", path, body=body, headers={"Content-Type": "application/json"})
        response = connection.getresponse()
        return response.status, response.read()


def validate_health(health, *, gpu_index=2):
    target = GPU_TARGETS[gpu_index]
    if not (health.get("status") == "ready" and health.get("model") == "Qwen3-4B"
            and health.get("model_path") == MODEL_PATH and health.get("physical_gpu_index") == gpu_index
            and health.get("cuda_visible_devices") == target["uuid"] and health.get("effective_top_k") == 20
            and health.get("dtype") == "torch.bfloat16" and health.get("max_output_tokens", 0) >= 4096
            and health.get("max_model_len", 0) >= 16384):
        raise ValueError(f"expected the existing physical GPU{gpu_index} Qwen3-4B service")


def idle_guard(health, *, gpu_index=2, allow_shared_gpu=False):
    """Require our service to have no clients; explicit sharing allows other residents."""
    validate_health(health, gpu_index=gpu_index)
    target = GPU_TARGETS[gpu_index]
    pid = health["pid"]
    proc = Path("/proc") / str(pid)
    if proc.stat().st_uid != os.getuid():
        raise RuntimeError(f"GPU{gpu_index} service is not owned by this user")
    argv = (proc / "cmdline").read_bytes().replace(b"\0", b" ").decode()
    if target["argv"] not in argv or f"--port {target['port']}" not in argv:
        raise RuntimeError(f"unexpected GPU{gpu_index} service command")
    if str((proc / "cwd").resolve()) != "/home/chenzhipeng/cll/bench":
        raise RuntimeError(f"unexpected GPU{gpu_index} service working directory")
    gpu = subprocess.check_output(["nvidia-smi", "-i", str(gpu_index), "--query-gpu=uuid,utilization.gpu,memory.used,memory.free", "--format=csv,noheader"], text=True).strip()
    if gpu.split(",")[0].strip() != target["uuid"]:
        raise RuntimeError("physical GPU index/UUID mismatch")
    rows = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid", "--format=csv,noheader"], text=True)
    pids = [int(r.split(",")[1].strip()) for r in rows.splitlines() if r.split(",")[0].strip() == target["uuid"]]
    if pid not in pids or (not allow_shared_gpu and pids != [pid]):
        raise RuntimeError(f"GPU{gpu_index} has a foreign process or resident service is absent")
    free_mib = int(re.search(r"\d+", gpu.split(",")[-1])[0])
    if allow_shared_gpu and free_mib < 4096:
        raise RuntimeError(f"GPU{gpu_index} has less than 4096 MiB free for this shared-service run")
    port = ":" + str(target["port"])
    sockets = subprocess.check_output(["ss", "-Htnp", "state", "established", "(", "sport", "=", port, "or", "dport", "=", port, ")"], text=True)
    if sockets.strip():
        raise RuntimeError(f"GPU{gpu_index} service has an established inference connection")
    return {"gpu": gpu, "service_pid": pid, "service_starttime": (proc / "stat").read_text().split()[21],
            "service_argv": argv, "established_connections": 0, "gpu_processes": pids,
            "allow_shared_gpu": allow_shared_gpu, "free_memory_mib": free_mib}


def initial_messages(session, policy_mode):
    initial = session.initial()
    tools = initial.pop("tools")
    policy = POLICY if policy_mode == "given" else "No applicability policy, skill or historical examples are supplied."
    system = SYSTEM if session.budget == BUDGET else SYSTEM.replace("budget of 6 calls", f"budget of {session.budget} calls")
    return [{"role": "system", "content": system + policy + "\nPublic tool definitions:\n" + json.dumps(tools, ensure_ascii=False)},
            {"role": "user", "content": "Initial observation: " + json.dumps(initial, ensure_ascii=False)}]


def parse_output(response):
    choice, = response["choices"]
    content = choice["message"]["content"]
    if not isinstance(content, str):
        raise ValueError("response content must be text")
    if content.count("</think>") != 1:
        return content.removeprefix("<think>"), "", None, "unclosed_native_thinking"
    reasoning, final = content.split("</think>", 1)
    reasoning, final = reasoning.removeprefix("<think>").strip(), final.strip()
    text = final
    fence = re.fullmatch(r"```(?:json)?\s*\n?(.*?)\n?```", text, flags=re.DOTALL)
    if fence:
        text = fence[1].strip()
    try:
        call = decode(text)
        if (not isinstance(call, dict) or set(call) != {"tool", "arguments"}
                or not isinstance(call["tool"], str) or not isinstance(call["arguments"], dict)):
            raise ValueError("expected exactly tool:string and arguments:object")
    except (ValueError, TypeError) as exc:
        return reasoning, final, None, str(exc)
    return reasoning, final, call, None


def validate_response(raw, prompt_tokens, *, gpu_index=2):
    runtime, usage = raw["local_runtime"], raw["usage"]
    if not (raw["model"] == "Qwen3-4B" and runtime["physical_gpu_index"] == gpu_index
            and runtime["physical_gpu_uuid"] == GPU_TARGETS[gpu_index]["uuid"] and runtime["enable_thinking"] is True
            and runtime["effective_top_k"] == 20 and runtime["max_output_tokens"] == 4096):
        raise ValueError("unexpected inference runtime")
    if not (usage["prompt_tokens"] == prompt_tokens and 0 < usage["completion_tokens"] <= 4096
            and usage["total_tokens"] == prompt_tokens + usage["completion_tokens"]):
        raise ValueError("token counts do not match the exact request")


def audit(out, token_counter, *, write_outputs=True):
    """Replay first raw outputs through the frozen environment without inference."""
    out = Path(out)
    manifest = json.loads((out / "manifest.json").read_bytes())
    for name, sha in manifest["code_sha256"].items():
        if digest(out / "provenance/parallel_review_env" / name) != sha:
            raise ValueError("frozen source changed: " + name)
    case = json.loads((out / "private_case.json").read_bytes())
    session = Session(case, training=manifest["feedback_to_model"], budget=manifest.get("tool_call_budget", BUDGET))
    messages = initial_messages(session, manifest["policy_mode"])
    if messages != json.loads((out / "initial_messages.json").read_bytes()):
        raise ValueError("initial messages differ")
    formats, tokens, truncated, unclosed, rows = 0, 0, 0, 0, []
    for folder in sorted((out / "steps").iterdir()):
        request = json.loads((folder / "request.json").read_bytes())
        if request != {"model": "Qwen3-4B", "messages": messages, **GENERATION}:
            raise ValueError("request context differs")
        raw = json.loads((folder / "raw_response.json").read_bytes())
        validate_response(raw, token_counter(messages), gpu_index=manifest.get("physical_gpu_index", 2))
        reasoning, final, call, error = parse_output(raw)
        if (folder / "native_reasoning.txt").read_bytes() != reasoning.encode("utf-8"):
            raise ValueError("reasoning split differs")
        if (folder / "final_answer.txt").read_bytes() != final.encode("utf-8"):
            raise ValueError("final split differs")
        event = session.step(call["tool"], call["arguments"]) if call else session.format_error()
        if event != json.loads((folder / "environment_event.json").read_bytes()):
            raise ValueError("environment replay differs")
        record = json.loads((folder / "PARSE.json").read_bytes())
        if record != {"call": call, "error": error}:
            raise ValueError("parse differs")
        state = json.loads((folder / "CALL_STATE.json").read_bytes())
        if state != {"status": "response_saved", "attempt": 1, "http_status": 200}:
            raise ValueError("request must have exactly one saved response")
        formats += int(call is None)
        tokens += raw["usage"]["completion_tokens"]
        truncated += int(raw["choices"][0]["finish_reason"] == "length")
        unclosed += int(error == "unclosed_native_thinking")
        messages.extend([{"role": "assistant", "content": final},
                         {"role": "user", "content": "Observation：" + json.dumps(event, ensure_ascii=False)}])
        rows.append({"step": event["step"], "call": call, "reward": session._last_reward,
                     "points": session.points, "remaining_calls": event["remaining_calls"]})
    if not session.done:
        raise ValueError("completed archive must contain a terminal episode")
    default_condition = "given_policy_feedback_development_smoke" if manifest["policy_mode"] == "given" else "hidden_policy_development_smoke"
    result = {**session.evaluation(), "condition": manifest.get("condition", default_condition),
              "source": manifest["source"], "actual_model_calls": len(rows) if manifest["source"] == "actual_model_api" else 0,
              "completion_tokens": tokens, "format_errors": formats, "truncated_responses": truncated,
              "unclosed_thinking": unclosed, "api_retries": 0, "extraction_calls": 0, "steps": rows}
    if write_outputs:
        write(out / "RESULT.json", result)
        write(out / "LOCAL_AUDIT.json", {"passed": True, "raw_responses_replayed": len(rows), "new_model_calls": 0,
                                         "exact_messages_and_token_counts": True, "first_response_actions_only": True,
                                         "frozen_source_verified": True})
    return result


def run(args, *, transport=exchange, token_counter=None, guard=idle_guard, source="actual_model_api"):
    out = Path(args.out).resolve()
    if out.exists():
        raise FileExistsError("fresh output required; never rerun an uncertain request")
    gpu_index = getattr(args, "gpu", 2)
    if gpu_index not in GPU_TARGETS:
        raise ValueError("supported physical GPUs are 2 and 6")
    allow_shared = getattr(args, "allow_shared_gpu", False)
    if transport is exchange:
        transport = partial(exchange, gpu_index=gpu_index)
    if guard is idle_guard:
        guard = partial(idle_guard, gpu_index=gpu_index, allow_shared_gpu=allow_shared)
    status, body = transport("/health")
    health = json.loads(body)
    if status != 200:
        raise RuntimeError("service health unavailable")
    validate_health(health, gpu_index=gpu_index)
    ownership = guard(health)
    if token_counter is None:
        from transformers import AutoTokenizer
        tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True, trust_remote_code=False)
        token_counter = lambda msgs: len(tokenizer.apply_chat_template(msgs, tokenize=True, add_generation_prompt=True, enable_thinking=True))
    case_path = getattr(args, "case", None)
    case = decode(Path(case_path).read_text(encoding="utf-8")) if case_path else example(args.example)
    session = Session(case, training=args.feedback, budget=getattr(args, "max_steps", BUDGET))
    messages = initial_messages(session, args.policy_mode)
    first_count = token_counter(messages)
    if first_count + 4096 > health["max_model_len"]:
        raise ValueError("context budget exhausted; no truncation allowed")
    out.mkdir(parents=True)
    code = out / "provenance/parallel_review_env"
    code_source = getattr(args, "code_source", None) or Path(__file__).parent
    shutil.copytree(code_source, code, ignore=shutil.ignore_patterns("__pycache__"))
    code_hashes = {p.relative_to(code).as_posix(): digest(p) for p in code.rglob("*") if p.is_file()}
    write(out / "private_case.json", case)
    write(out / "service_health.json", health)
    write(out / "ownership_idle_guard.json", ownership)
    write(out / "initial_messages.json", messages)
    (out / "given_policy.txt").write_text(POLICY if args.policy_mode == "given" else "", encoding="utf-8")
    manifest = {"source": "prepared_no_inference" if args.dry_run else source, "example": args.example,
                "policy_mode": args.policy_mode, "given_rules_provided": args.policy_mode == "given",
                "feedback_to_model": args.feedback, "skill_provided": False, "examples_provided": False,
                "formal_benchmark": False, "synthetic_trajectory_generation": False, "pid": os.getpid(),
                "physical_gpu_index": gpu_index, "gpu_uuid": GPU_TARGETS[gpu_index]["uuid"],
                "endpoint": f"http://127.0.0.1:{GPU_TARGETS[gpu_index]['port']}/v1/chat/completions",
                "allow_shared_gpu": allow_shared,
                "generation": GENERATION, "backend_top_k": 20, "seed": None, "tool_call_budget": session.budget,
                "code_sha256": code_hashes, "api_retries": 0, "extraction_calls": 0,
                "native_reasoning_in_next_turn_context": False, "parser": "strict_tool_arguments_json_v1"}
    if case_path:
        manifest.update(case_id=getattr(args, "case_id", None), case_source=str(case_path),
                        condition=getattr(args, "condition", "given_policy_no_feedback_test12_reference"))
    write(out / "manifest.json", manifest)
    write(out / "PREFLIGHT.json", {"input_tokens": first_count, "output_budget": 4096, "max_model_len": health["max_model_len"], "fits": True, "model_calls": 0})
    write(out / "progress.json", {"status": "prepared_no_inference" if args.dry_run else "ready", "actual_model_calls": 0})
    if args.dry_run:
        return
    started = time.monotonic()
    try:
        for index in range(1, session.budget + 1):
            prompt_tokens = token_counter(messages)
            if prompt_tokens + 4096 > health["max_model_len"]:
                raise ValueError("context budget exhausted; no truncation allowed")
            folder = out / "steps" / f"{index:02d}"
            write(folder / "IDLE_GUARD.json", guard(health))
            request = {"model": "Qwen3-4B", "messages": copy.deepcopy(messages), **GENERATION}
            write(folder / "request.json", request)
            write(folder / "CALL_STATE.json", {"status": "started_no_retry", "attempt": 1, "prompt_tokens": prompt_tokens})
            write(out / "progress.json", {"status": "waiting_model", "step": index, "actual_model_calls": index,
                                           "points": session.points, "elapsed_seconds": round(time.monotonic()-started, 3)})
            status, body = transport("/v1/chat/completions", request)
            (folder / "raw_response.json").write_bytes(body)
            write(folder / "CALL_STATE.json", {"status": "response_saved", "attempt": 1, "http_status": status})
            if status != 200:
                raise RuntimeError("inference service returned HTTP " + str(status))
            raw = json.loads(body)
            validate_response(raw, prompt_tokens, gpu_index=gpu_index)
            reasoning, final, call, error = parse_output(raw)
            (folder / "native_reasoning.txt").write_bytes(reasoning.encode("utf-8"))
            (folder / "final_answer.txt").write_bytes(final.encode("utf-8"))
            write(folder / "PARSE.json", {"call": call, "error": error})
            event = session.step(call["tool"], call["arguments"]) if call else session.format_error()
            write(folder / "environment_event.json", event)
            messages.extend([{"role": "assistant", "content": final},
                             {"role": "user", "content": "Observation：" + json.dumps(event, ensure_ascii=False)}])
            print(json.dumps({"step": index, "call": call, "reward": session._last_reward, "points": session.points,
                              "done": session.done, "completion_tokens": raw["usage"]["completion_tokens"]}, ensure_ascii=False), flush=True)
            if session.done:
                break
        result = audit(out, token_counter)
        result["elapsed_seconds"] = round(time.monotonic() - started, 3)
        write(out / "RESULT.json", result)
        write(out / "progress.json", {"status": "complete", "actual_model_calls": result["actual_model_calls"],
                                       "points": result["points"], "max_points": result["max_points"], "task_success": result["task_success"]})
        write(out / "COMPLETE.json", {"status": "complete", "task_success": result["task_success"],
                                       "actual_model_calls": result["actual_model_calls"], "audit_passed": True})
        feedback_label = "Training feedback enabled" if args.feedback else "Feedback recorded by the backend"
        summary = ["# PR01 model execution", "", f"Given-rules execution. {feedback_label}.", "",
                   f"Task success: {result['task_success']}. Process points: {result['points']}/{result['max_points']}. Model calls: {result['actual_model_calls']}.", "",
                   "| Step | Tool | Points added | Total |", "|---|---|---:|---:|"]
        for row in result["steps"]:
            action = row["call"]
            label = action["tool"] + (" " + action["arguments"].get("check_id", "")) if action else "Invalid format, no tool executed"
            summary.append(f"| {row['step']} | {label} | {row['reward']} | {row['points']} |")
        summary.extend(["", "The run records each request, raw response, native reasoning, final text and environment feedback. It uses one attempt per call."])
        (out / "SUMMARY.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
        archive = out.with_suffix(".zip")
        with ZipFile(archive, "x", ZIP_DEFLATED) as z:
            for p in sorted(out.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(out).as_posix())
        with ZipFile(archive) as z:
            if z.testzip() is not None:
                raise RuntimeError("archive CRC failed")
        write(out / "ARCHIVE.json", {"path": str(archive), "sha256": digest(archive), "bytes": archive.stat().st_size})
    except Exception:
        write(out / "FATAL.json", {"error": traceback.format_exc(), "retry": False, "pid": os.getpid()})
        write(out / "progress.json", {"status": "fatal_no_retry", "environment_calls": session.calls})
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--example", choices=("all_valid", "account_issue"), default="account_issue")
    parser.add_argument("--case", type=Path, help="one frozen backend case JSON")
    parser.add_argument("--case-id")
    parser.add_argument("--policy-mode", choices=("given", "hidden"), default="given")
    parser.add_argument("--feedback", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-steps", type=int, default=BUDGET)
    parser.add_argument("--gpu", type=int, choices=(2, 6), default=2)
    parser.add_argument("--allow-shared-gpu", action="store_true", help="explicitly authorized coexistence with other GPU residents")
    args = parser.parse_args()
    run(args)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
