"""Run the frozen PR01 test12 serially, with given policy and hidden live rewards."""
from __future__ import annotations

import argparse
import copy
from functools import partial
import json
import os
from pathlib import Path
import shutil
import sys
import time
import traceback
from types import SimpleNamespace
from zipfile import ZIP_DEFLATED, ZipFile

from .build_test12 import audit_dataset, file_hashes
from .core import BUDGET, Session
from .run_qwen import (MODEL_PATH, GENERATION, GPU_TARGETS, digest, exchange, idle_guard, initial_messages,
                       run, audit, validate_health, write)

CONDITION = "given_policy_no_feedback_test12_reference"


def read(path):
    return json.loads(Path(path).read_bytes())


def counter_from_tokenizer():
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH, local_files_only=True, trust_remote_code=False)
    return lambda messages: len(tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True, enable_thinking=True))


def compare_initial_requests(data, baseline, max_steps):
    """Prove first requests change only the tool budget, never task facts or rules."""
    data, baseline = Path(data), Path(baseline)
    previous = read(baseline / "manifest.json")
    assert previous["generation"] == GENERATION
    assert previous["given_rules_provided"] and previous["feedback_to_model"] is False
    assert file_hashes(data) == previous["dataset_sha256"]
    comparisons = []
    for ident in previous["case_ids"]:
        old = read(baseline / "cases" / ident / "steps/01/request.json")
        old_budget = read(baseline / "cases" / ident / "manifest.json")["tool_call_budget"]
        assert old_budget == BUDGET == 6
        case = read(data / "private/cases" / (ident + ".json"))
        assert old == {"model": "Qwen3-4B", "messages": initial_messages(Session(case, budget=old_budget), "given"), **GENERATION}
        expected = copy.deepcopy(old)
        if max_steps != old_budget:
            expected["messages"][0]["content"] = expected["messages"][0]["content"].replace("budget of 6 calls", f"budget of {max_steps} calls")
            prefix = "Initial observation: "
            initial = json.loads(expected["messages"][1]["content"].removeprefix(prefix))
            initial["tool_call_budget"] = max_steps
            initial["protocol"] = initial["protocol"].replace("call 6", f"call {max_steps}")
            expected["messages"][1]["content"] = prefix + json.dumps(initial, ensure_ascii=False)
        actual = {"model": "Qwen3-4B", "messages": initial_messages(Session(case, budget=max_steps), "given"), **GENERATION}
        assert actual == expected, "unexpected request change: " + ident
        comparisons.append({"id": ident, "only_budget_changed": True,
                            "old_request_sha256": digest(baseline / "cases" / ident / "steps/01/request.json")})
    return {"passed": True, "baseline": str(baseline), "old_budget": 6, "new_budget": max_steps,
            "dataset_bytes_unchanged": True, "generation_unchanged": True,
            "policy_and_tool_definitions_unchanged": True, "cases": comparisons, "model_calls": 0}


def diagnose(folder, result):
    inspected = [r["call"]["arguments"].get("check_id") for r in result["steps"]
                 if r["call"] and r["call"]["tool"] == "inspect"
                 and isinstance(r["call"]["arguments"].get("check_id"), str)]
    required = set(result["required_checks"])
    last = result["steps"][-1]["call"]
    report = last["arguments"].get("report") if last and last["tool"] == "submit_report" else None
    listed = [x["check_id"] for x in report.get("checks", []) if isinstance(x, dict) and isinstance(x.get("check_id"), str)] if isinstance(report, dict) and isinstance(report.get("checks"), list) else []
    return {"inspected": inspected, "extra_inspected": sorted(set(inspected) - required - {None}),
            "report_checks": listed, "extra_reported": sorted(set(listed) - required - {None}),
            "missing_reported": sorted(required - set(listed)),
            "submitted": result["termination_reason"] == "submitted"}


def render_trajectories(out, results):
    """Verbatim actual text, parsed calls and observed feedback; no invented thoughts."""
    index = ["# PR01 test12 trajectory index", "", "The model received complete rules and one independent attempt per case. The backend retained live rewards.",
             "Raw responses and reasoning are retained. The process scores below are backend annotations.", "",
             "| Case | Success | Process points | Action sequence |", "|---|---|---|---|"]
    trajectory_dir = out / "actual_trajectories"
    trajectory_dir.mkdir()
    for ident, result in results.items():
        case_dir = out / "cases" / ident
        initial = read(case_dir / "initial_messages.json")
        lines = [f"# {ident} model interaction", "", f"Source: {result['source']}. Full rules, hidden live rewards and original responses.", "",
                 "## Initial user message", "", "```text", initial[1]["content"], "```", ""]
        labels = []
        for row in result["steps"]:
            folder = case_dir / "steps" / f"{row['step']:02d}"
            action = row["call"]
            label = action["tool"] + (":" + str(action["arguments"]["check_id"]) if action["tool"] == "inspect" and "check_id" in action["arguments"] else "") if action else "format_error"
            labels.append(label)
            lines += [f"## Step {row['step']}", "", "### Native reasoning", "", "```text",
                      (folder / "native_reasoning.txt").read_text(encoding="utf-8"), "```", "",
                      "### Final text", "", "```text", (folder / "final_answer.txt").read_text(encoding="utf-8"), "```", "",
                      "### Observation sent to the model", "", "```json",
                      json.dumps(read(folder / "environment_event.json"), ensure_ascii=False, indent=2), "```", "",
                      f"Backend process score: +{row['reward']} this step, {row['points']}/{result['max_points']} total.", ""]
        lines += ["## Backend terminal grade", "", "```json", json.dumps({k: v for k, v in result.items() if k != "steps"}, ensure_ascii=False, indent=2), "```", ""]
        (trajectory_dir / (ident + ".md")).write_bytes(("\n".join(lines)).encode("utf-8"))
        index.append(f"| [{ident}](actual_trajectories/{ident}.md) | {result['task_success']} | {result['points']}/{result['max_points']} | {' → '.join(labels)} |")
    (out / "ACTUAL_TRAJECTORIES.md").write_bytes(("\n".join(index) + "\n").encode("utf-8"))


def audit_batch(out, token_counter):
    out = Path(out)
    manifest = read(out / "manifest.json")
    data = out / "provenance/data"
    assert file_hashes(data) == manifest["dataset_sha256"]
    assert audit_dataset(data)["passed"]
    results = {}
    for ident in manifest["case_ids"]:
        folder = out / "cases" / ident
        assert read(folder / "private_case.json") == read(data / "private/cases" / (ident + ".json"))
        recorded = read(folder / "RESULT.json")
        replay = audit(folder, token_counter, write_outputs=False)
        assert {k: v for k, v in recorded.items() if k != "elapsed_seconds"} == replay
        assert read(folder / "manifest.json")["feedback_to_model"] is False
        assert read(folder / "manifest.json")["given_rules_provided"] is True
        assert read(folder / "manifest.json")["code_sha256"] == manifest["code_sha256"]
        for step in (folder / "steps").iterdir():
            event = read(step / "environment_event.json")
            assert not ({"reward", "cumulative_reward", "progress", "max_points", "task_success", "required_checks"} & event.keys())
        results[ident] = recorded
    assert len(results) == 12
    return results


def run_batch(args, *, episode_runner=run, transport=exchange, guard=idle_guard, token_counter=None, source="actual_model_api"):
    out, data = Path(args.out).resolve(), Path(args.data).resolve()
    max_steps = getattr(args, "max_steps", BUDGET)
    if type(max_steps) is not int or max_steps < 1:
        raise ValueError("max_steps must be a positive integer")
    gpu_index = getattr(args, "gpu", 2)
    if gpu_index not in GPU_TARGETS:
        raise ValueError("supported physical GPUs are 2 and 6")
    allow_shared = getattr(args, "allow_shared_gpu", False)
    if transport is exchange:
        transport = partial(exchange, gpu_index=gpu_index)
    if guard is idle_guard:
        guard = partial(idle_guard, gpu_index=gpu_index, allow_shared_gpu=allow_shared)
    if out.exists():
        raise FileExistsError("fresh batch output required; no automatic resume or case retries")
    audit_dataset(data)
    status, body = transport("/health")
    health = json.loads(body)
    assert status == 200
    validate_health(health, gpu_index=gpu_index)
    ownership = guard(health)
    token_counter = token_counter or counter_from_tokenizer()
    questions = [json.loads(x) for x in (data / "public/test/questions.jsonl").read_bytes().splitlines()]
    preflight = []
    for row in questions:
        case = read(data / "private/cases" / (row["id"] + ".json"))
        messages = initial_messages(Session(case, budget=max_steps), "given")
        count = token_counter(messages)
        if count + 4096 > health["max_model_len"]:
            raise ValueError("context budget does not fit for " + row["id"])
        preflight.append({"id": row["id"], "input_tokens": count, "output_budget": 4096, "fits": True})
    baseline = getattr(args, "compare_to", None)
    comparison = compare_initial_requests(data, baseline, max_steps) if baseline else None
    out.mkdir(parents=True)
    frozen_data = Path(shutil.copytree(data, out / "provenance/data"))
    code = Path(shutil.copytree(Path(__file__).parent, out / "provenance/parallel_review_env", ignore=shutil.ignore_patterns("__pycache__")))
    code_hashes = {p.relative_to(code).as_posix(): digest(p) for p in code.rglob("*") if p.is_file()}
    manifest = {"condition": CONDITION, "source": "prepared_no_inference" if args.dry_run else source,
                "case_ids": [q["id"] for q in questions], "case_count": 12, "model": "Qwen3-4B",
                "physical_gpu_index": gpu_index, "gpu_uuid": GPU_TARGETS[gpu_index]["uuid"],
                "service_pid": health["pid"], "generation": GENERATION, "allow_shared_gpu": allow_shared,
                "backend_top_k": 20, "seed": None, "given_rules_provided": True, "feedback_to_model": False,
                "skill_provided": False, "examples_provided": False, "independent_context_per_case": True,
                "api_retries": 0, "case_retries": 0, "extraction_calls": 0, "maximum_actual_model_calls": 12 * max_steps,
                "tool_call_budget": max_steps, "dataset_original_budget": read(data / "manifest.json")["tool_call_budget"],
                "synthetic_trajectory_generation": False, "pid": os.getpid(), "code_sha256": code_hashes,
                "dataset_sha256": file_hashes(frozen_data)}
    write(out / "manifest.json", manifest)
    write(out / "PREFLIGHT.json", {"cases": preflight, "model_calls": 0})
    write(out / "GPU2_IDLE_GUARD.json", ownership)
    if comparison:
        write(out / "BUDGET_COMPARISON.json", comparison)
    if args.dry_run:
        write(out / "progress.json", {"status": "prepared_no_inference", "completed_cases": 0, "actual_model_calls": 0})
        return
    results, started = {}, time.monotonic()
    try:
        for row in questions:
            ident = row["id"]
            write(out / "progress.json", {"status": "running", "current_case": ident, "completed_cases": len(results),
                                           "planned_cases": 12, "completed_model_calls": sum(r["actual_model_calls"] for r in results.values())})
            episode_args = SimpleNamespace(out=out / "cases" / ident, example=None, case_id=ident,
                                           case=frozen_data / "private/cases" / (ident + ".json"),
                                           code_source=code, condition=CONDITION, policy_mode="given", feedback=False,
                                           max_steps=max_steps, gpu=gpu_index, allow_shared_gpu=allow_shared, dry_run=False)
            episode_runner(episode_args, transport=transport, guard=guard, token_counter=token_counter, source=source)
            results[ident] = read(out / "cases" / ident / "RESULT.json")
            write(out / "RESULTS_PARTIAL.json", results)
            print(json.dumps({"case": ident, "completed": len(results), "success": results[ident]["task_success"],
                              "points": results[ident]["points"], "max_points": results[ident]["max_points"]}), flush=True)
        audited = audit_batch(out, token_counter)
        assert audited == results
        metrics = {"condition": CONDITION, "cases": 12, "correct": sum(r["task_success"] for r in results.values()),
                   "actual_model_calls": sum(r["actual_model_calls"] for r in results.values()),
                   "model_responses": sum(len(r["steps"]) for r in results.values()),
                   "completion_tokens": sum(r["completion_tokens"] for r in results.values()),
                   "format_errors": sum(r["format_errors"] for r in results.values()),
                   "truncated_responses": sum(r["truncated_responses"] for r in results.values()),
                   "unclosed_thinking": sum(r["unclosed_thinking"] for r in results.values()),
                   "submitted": sum(r["termination_reason"] == "submitted" for r in results.values()),
                   "budget_exhaustions": sum(r["termination_reason"] == "tool_call_budget_exhausted" for r in results.values()),
                   "mean_check_coverage": sum(r["points"] / r["max_points"] for r in results.values()) / 12,
                   "elapsed_seconds": round(time.monotonic() - started, 3), "api_retries": 0, "extraction_calls": 0,
                   "given_rules_provided": True, "feedback_to_model": False,
                   "not_a_skill_learning_score": True, "tool_call_budget": max_steps, "physical_gpu_index": gpu_index}
        metrics["accuracy"] = metrics["correct"] / 12
        diagnostics = {ident: diagnose(out / "cases" / ident, r) for ident, r in results.items()}
        write(out / "RESULTS.json", results)
        write(out / "METRICS.json", metrics)
        write(out / "DIAGNOSTICS.json", diagnostics)
        write(out / "LOCAL_AUDIT.json", {"passed": True, "cases_replayed": 12, "raw_responses_replayed": metrics["model_responses"],
                                         "exact_requests_and_cpu_tokenizer": True, "test_rewards_hidden": True,
                                         "dataset_and_code_hashes_verified": True, "new_model_calls": 0})
        render_trajectories(out, results)
        summary = ["# PR01 test12 given-rules evaluation", "", f"Twelve frozen questions with a {max_steps}-call limit. Each case has a fresh context, full rules, hidden live rewards and one attempt.", "",
                   f"Complete successes: {metrics['correct']}/12. Model calls: {metrics['actual_model_calls']}. Submissions: {metrics['submitted']}/12. Budget exhaustions: {metrics['budget_exhaustions']}.", "",
                   "This given-rules baseline records model execution and errors.", "",
                   "[Full trajectory index](ACTUAL_TRAJECTORIES.md)", ""]
        (out / "SUMMARY.md").write_bytes(("\n".join(summary)).encode("utf-8"))
        write(out / "progress.json", {"status": "complete", "completed_cases": 12, "actual_model_calls": metrics["actual_model_calls"], "correct": metrics["correct"]})
        write(out / "COMPLETE.json", {"status": "complete", "cases": 12, "correct": metrics["correct"], "audit_passed": True})
        archive = out.with_suffix(".zip")
        with ZipFile(archive, "x", ZIP_DEFLATED) as z:
            for p in sorted(out.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(out).as_posix())
        with ZipFile(archive) as z:
            assert z.testzip() is None
        write(out / "ARCHIVE.json", {"path": str(archive), "sha256": digest(archive), "bytes": archive.stat().st_size})
    except Exception:
        write(out / "FATAL.json", {"error": traceback.format_exc(), "retry": False, "completed_cases": list(results)})
        write(out / "progress.json", {"status": "fatal_no_retry", "completed_cases": len(results)})
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--max-steps", type=int, default=BUDGET)
    parser.add_argument("--compare-to", type=Path, help="completed six-step batch; verify budget-only initial-request changes")
    parser.add_argument("--gpu", type=int, choices=(2, 6), default=2)
    parser.add_argument("--allow-shared-gpu", action="store_true")
    args = parser.parse_args()
    run_batch(args)


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
