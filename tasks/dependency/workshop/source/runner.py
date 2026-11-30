"""Workshop inputs and offline verification of recorded episodes."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from skill_experiments.model import Settings, save, split_response
from .core import TOOLS, goal_description, output_code
from .instances import load_mechanism

CONDITIONS = ("none", "given_rules", "qwen_one", "qwen_twenty", "trace2skill")


def read(path):
    return json.loads(Path(path).read_bytes())


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def text_sha(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def correct_rules(adapter, instance):
    config = load_mechanism(instance)
    return json.dumps({
        "scope": "These processing and acceptance rules apply to every work order in this instance.",
        "processing": {
            TOOLS[node]: {"requires_all": [output_code(p) for p in parents], "produces": [output_code(node)]}
            for node, parents in config["rule"].items()
        },
        "product_acceptance": {
            goal_description(goal)[1]: {"requires_all": [output_code(node) for node in nodes]}
            for goal, nodes in config["goals"].items()
        },
        "planning": "Reuse the outputs already present. For a local output, produce the named output. "
                    "For a product or delivery, satisfy every input in its acceptance rule. "
                    "Finish with the submission_tool named in the work order."
    }, ensure_ascii=False, separators=(",", ":"))


def joined_skills(parts):
    return "\n\n".join("## Training record " + ident + "\n" + skill for ident, skill in parts)


def metrics(rows):
    count = len(rows)
    fields = {"success_accuracy": "task_success", "success_and_optimal_accuracy": "success_and_optimal",
              "mean_efficiency": "qualified_call_efficiency", "mean_process_score": "necessary_output_process_score",
              "mean_prefix_diagnostic": "prefix_score_diagnostic"}
    return {"tested": count, "correct": sum(r["task_success"] for r in rows),
            "success_and_optimal": sum(r["success_and_optimal"] for r in rows),
            **{k: sum(r[v] for r in rows) / count if count else None for k, v in fields.items()},
            "test_model_calls": sum(r["model_calls"] for r in rows)}


def audit_run(adapter, out, config):
    """Replay archived responses and exact contexts without calling any service."""
    out, checked = Path(out), 0
    settings = Settings(**config["settings"])
    ledger = read(out / "CALL_LEDGER.json")
    require(len({r["folder"] for r in ledger}) == len(ledger), "Duplicate call ledger entries")
    calls = {}
    for row in ledger:
        path = out / row["folder"]
        require(path.resolve().is_relative_to((out / "calls").resolve()), "Call folder escapes result directory")
        state, request, raw = (read(path / name) for name in ("CALL_STATE.json", "request.json", "raw_response.json"))
        require(state["status"] == "response_saved" and state["attempt"] == 1, "Incomplete/retried response")
        require(state["metadata"] == {k: v for k, v in row.items() if k != "folder"}, "Call metadata differs")
        require(row["condition"] in config["conditions"] and row["instance"] in config["instances"], "Unexpected call selection")
        trace = row["condition"] == "trace2skill" and row["endpoint"] == "extraction"
        valid_trace = trace and (row["phase"].startswith("analysis/") or row["phase"] in ("map", "merge", "translation", "verification"))
        require(valid_trace or (row["phase"], row["endpoint"]) in (("induction", "extraction"), ("test", "test")), "Unexpected call phase")
        require(not trace or valid_trace, "Unexpected Trace2Skill phase")
        cap = (settings.test_tokens if row["endpoint"] == "test" else settings.trace_budget(row["phase"]) if trace else
               settings.extraction_tokens if row["trace"] == "all20" else settings.individual_tokens)
        require(request["max_tokens"] == cap and request["chat_template_kwargs"]["enable_thinking"] is True, "Generation settings changed")
        for name in ("model", "temperature", "top_p", "top_k"):
            require(request[name] == config["settings"][name], "Request setting differs: " + name)
        usage = raw["usage"]
        require(raw["model"] == config["settings"]["model"] and state["finish_reason"] == raw["choices"][0]["finish_reason"],
                "Saved model or finish reason differs")
        require(usage["prompt_tokens"] == state["input_tokens"] and 0 < usage["completion_tokens"] <= cap
                and usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"], "Invalid saved token counts")
        if state["source"] == "actual_model_api":
            expected, actual = config["endpoints"][row["endpoint"]], raw["local_runtime"]
            require(actual["physical_gpu_index"] == expected["gpu_index"] and actual["physical_gpu_uuid"] == expected["gpu_uuid"]
                    and actual["enable_thinking"] is True and actual["effective_top_k"] == config["settings"]["top_k"]
                    and actual["max_output_tokens"] == cap, "Saved physical model runtime differs")
        reasoning, final, closed = split_response(raw)
        require((path / "final.txt").read_bytes() == final.encode("utf-8") and state["thinking_closed"] == closed, "Raw/final response mismatch")
        require((path / "native_reasoning.txt").read_bytes() == reasoning.encode("utf-8"), "Saved reasoning mismatch")
        if row["phase"] == "induction":
            require(request["messages"] == adapter.induction_messages(row["instance"], None if row["trace"] == "all20" else row["trace"]),
                    "Induction input differs")
            base = out / "conditions" / row["condition"] / "instances" / row["instance"]
            skill = base / ("SKILL.md" if row["trace"] == "all20" else "individual/" + row["trace"] + ".md")
            if skill.exists():
                require(skill.read_bytes() == final.encode("utf-8"), "First skill output changed")
        calls[row["folder"]] = (row, state, request, final)
    used, all_rows = set(), []
    results = read(out / "RESULTS.json")
    for condition in config["conditions"]:
        for instance in config["instances"]:
            base = out / "conditions" / condition / "instances" / instance
            status = results[instance][condition]["status"]
            if condition == "trace2skill":
                from .trace2skill import audit_extraction
                audit_extraction(adapter, instance, base, [v for v in calls.values() if v[0]["condition"] == condition
                                 and v[0]["instance"] == instance and v[0]["endpoint"] == "extraction"], status, config)
            induction = [v for v in calls.values() if v[0]["condition"] == condition and v[0]["instance"] == instance and v[0]["phase"] == "induction"]
            traces = ["all20"] if condition == "qwen_one" else [r["id"] for r in adapter.training(instance)] if condition == "qwen_twenty" else []
            require([v[0]["trace"] for v in induction] == traces, "Missing, repeated or reordered induction calls")
            failed = [v[0]["trace"] for v in induction if not v[1]["thinking_closed"] or v[1]["finish_reason"] != "stop" or not v[3].strip()]
            if failed:
                require(status == "skipped_extraction_failed" and [f["trace"] for f in read(base / "EXTRACTION_FAILED.json")["failed_traces"]] == failed,
                        "Incomplete skill was used or its failure was not preserved")
            elif condition != "trace2skill":
                require(status != "skipped_extraction_failed", "Complete extraction was incorrectly marked failed")
            if status.startswith("skipped_"):
                require(status in ("skipped_extraction_failed", "skipped_context_limit"), "Unknown skip status")
                require(not list((base / "cases").glob("*/RESULT.json")), "Skipped instance contains evaluated tests")
                continue
            require(status == "complete", "Incomplete instance")
            context = (base / "CONTEXT.txt").read_bytes().decode("utf-8")
            kind = "none" if condition == "none" else "rules" if condition == "given_rules" else "skill"
            expected = "" if condition == "none" else correct_rules(adapter, instance) if condition == "given_rules" else (base / "SKILL.md").read_bytes().decode("utf-8")
            require(context == expected, "Frozen reference context differs")
            if condition == "qwen_twenty":
                parts = [(r["id"], (base / "individual" / (r["id"] + ".md")).read_bytes().decode("utf-8")) for r in adapter.training(instance)]
                require(context == joined_skills(parts), "Twenty-skill concatenation differs")
            instance_rows = []
            for q in adapter.questions(instance):
                ep = adapter.session(instance, q)
                messages = ep.messages(kind, context)
                case = base / "cases" / q["id"]
                steps = read(case / "STEPS.json")
                for number, saved in enumerate(steps, 1):
                    row, state, request, final = calls[saved["call_folder"]]
                    require(saved["call_folder"] not in used, "A model response was reused")
                    used.add(saved["call_folder"])
                    require(row["phase"] == "test" and row["condition"] == condition and row["instance"] == instance
                            and row["case"] == q["id"] and row["step"] == number == saved["step"]
                            and saved["final"] == final and request["messages"] == messages, "Execution context/metadata differs")
                    actual = ep.step(final, usable=state["thinking_closed"])
                    require(actual == {k: saved[k] for k in actual}, "Saved environment transition differs")
                    messages.extend([{"role": "assistant", "content": final}, {"role": "user", "content": ep.observation_message(actual["observation"])}])
                saved_result = read(case / "RESULT.json")
                require(ep.done and all(saved_result[k] == v for k, v in ep.grade().items()), "Saved case grade differs")
                require(saved_result["model_calls"] == len(steps) and saved_result["instance"] == instance
                        and saved_result["condition"] == condition and saved_result["id"] == q["id"]
                        and saved_result["format_errors"] == sum(s["parse_error"] is not None for s in steps), "Case summary differs")
                instance_rows.append(saved_result)
                all_rows.append(saved_result)
                checked += 1
            require(results[instance][condition] == {"status": "complete", **metrics(instance_rows)}, "Instance metrics differ")
    require(len(used) == sum(r["phase"] == "test" for r in ledger), "Orphan test calls in ledger")
    aggregate = read(out / "AGGREGATE.json")
    for condition in config["conditions"]:
        expected = metrics([r for r in all_rows if r["condition"] == condition])
        require(all(aggregate[condition][k] == v for k, v in expected.items()), "Aggregate metrics differ")
    report = {"passed": True, "calls_checked": len(ledger), "cases_replayed": checked,
              "first_raw_responses_and_exact_contexts": True, "new_model_calls_by_audit": 0}
    save(out / "AUDIT.json", report)
    return report
