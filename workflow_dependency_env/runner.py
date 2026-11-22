"""Reusable workflow driver; no model service or dataset is hardcoded."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

from skill_experiments.model import ContextLimit, IncompleteSkill, Settings, save, split_response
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


class Runner:
    def __init__(self, adapter, model, out, config, *, trace_extractor=None):
        self.adapter, self.model, self.out, self.config = adapter, model, Path(out), config
        self.results, self.stage, self.case_rows = {}, {}, []
        self.planned = {iid: len(adapter.questions(iid)) for iid in config["instances"]}
        self.total = sum(self.planned.values()) * len(config["conditions"])
        self.trace_extractor = trace_extractor

    def progress(self, **extra):
        self.stage.update(extra)
        save(self.out / "progress.json", {"at": now(), "saved_or_started_model_calls": len(self.model.calls),
             "completed_test_cases": len(self.case_rows), "planned_test_cases": self.total, **self.stage})
        detail = " ".join(str(self.stage.get(k, "")) for k in ("condition", "instance", "phase", "case", "step"))
        print(f"[{now()}] {detail} | completed={len(self.case_rows)}/{self.total} calls={len(self.model.calls)}", flush=True)

    def generate(self, messages, budget, metadata):
        self.progress(**{k: metadata.get(k, "") for k in ("condition", "instance", "phase", "case", "step")})
        try:
            return self.model.generate(messages, budget, metadata)
        finally:
            save(self.out / "CALL_LEDGER.json", self.model.calls)

    def aggregate(self):
        aggregate = {}
        for condition in self.config["conditions"]:
            rows = [r for r in self.case_rows if r["condition"] == condition]
            states = [self.results.get(i, {}).get(condition, {}) for i in self.config["instances"]]
            skipped = [i for i, s in zip(self.config["instances"], states) if s.get("status", "").startswith("skipped_")]
            complete = all(s.get("status") == "complete" or s.get("status", "").startswith("skipped_") for s in states)
            aggregate[condition] = {**metrics(rows), "planned": sum(self.planned.values()),
                "status": ("complete_with_skips" if skipped else "complete") if complete else "running_or_pending",
                "complete_instances": sum(s.get("status") == "complete" for s in states), "skipped_instances": skipped,
                "denominator": "Actually evaluated questions; pending/skipped questions excluded and skips reported separately.",
                "by_test_category": {category: metrics([r for r in rows if r["category"] == category])
                                     for category in sorted({r["category"] for r in rows if r["category"] is not None})}}
        save(self.out / "RESULTS.json", self.results)
        save(self.out / "AGGREGATE.json", aggregate)

    def extract(self, instance, condition, folder):
        if condition == "trace2skill":
            # The original combined evolver owns scheduling and user messages.
            # Route its calls through the same progress/first-response ledger.
            from .trace2skill import build_extractor
            extractor = self.trace_extractor or build_extractor(self.config)
            bridge = SimpleNamespace(settings=self.model.settings, calls=self.model.calls, generate=self.generate)
            try:
                context = extractor.extract(self.adapter, instance, folder / "trace2skill", bridge)
            except (IncompleteSkill, ContextLimit) as exc:
                save(folder / "EXTRACTION_FAILED.json", {"reason": str(exc), "partial_set_not_used": True,
                     "first_responses_preserved": True, "no_retry": True})
                return None
            save(folder / "SKILL.md", context)
            save(folder / "SKILL_INDEX.json", {"sha256": text_sha(context),
                 "source": "trace2skill/SKILL_BUNDLE.json", "all_reference_files_included_verbatim": True})
            return context
        ids = [None] if condition == "qwen_one" else [r["id"] for r in self.adapter.training(instance)]
        parts, failures = [], []
        for ident in ids:
            cap = self.model.settings.extraction_tokens if ident is None else self.model.settings.individual_tokens
            generation = self.generate(self.adapter.induction_messages(instance, ident), cap,
                {"endpoint": "extraction", "condition": condition, "instance": instance, "phase": "induction", "trace": ident or "all20"})
            try:
                skill = generation.skill()
            except IncompleteSkill as exc:
                failures.append({"trace": ident or "all20", "reason": str(exc), "source_call": self.model.calls[-1]["folder"]})
                continue
            parts.append((ident, skill))
            save(folder / ("SKILL.md" if ident is None else "individual/" + ident + ".md"), skill)
        if failures:
            save(folder / "EXTRACTION_FAILED.json", {"failed_traces": failures, "complete_skills": len(parts),
                 "partial_set_not_used": True, "first_responses_preserved": True, "no_retry": True})
            return None
        combined = parts[0][1] if condition == "qwen_one" else joined_skills(parts)
        save(folder / "SKILL.md", combined)
        save(folder / "SKILL_INDEX.json", {"sha256": text_sha(combined), "parts": [
             {"trace": ident or "all20", "sha256": text_sha(skill), "bytes": len(skill.encode("utf-8"))} for ident, skill in parts],
             "concatenation": "Complete first finals in training order, with external headings; no editing or compression."})
        return combined

    def evaluate(self, instance, condition, folder, kind, context):
        save(folder / "CONTEXT.txt", context)
        digest, questions = text_sha(context), self.adapter.questions(instance)
        try:
            for q in questions:
                self.model.preflight(self.adapter.session(instance, q).messages(kind, context), self.model.settings.test_tokens)
        except ContextLimit as exc:
            result = {"status": "skipped_context_limit", "tested": 0, "skipped": len(questions), "reason": str(exc)}
            save(folder / "SKIPPED.json", {**result, "no_truncation_or_resampling": True})
            return result
        # Optional author labels affect only category summaries, never model actions or scoring.
        key = self.adapter.data / "private" / instance / "ANSWER_KEY.json"
        categories = {r["id"]: r.get("category") for r in read(key)} if key.is_file() else {}
        rows = []
        for q in questions:
            ep = self.adapter.session(instance, q)
            messages, steps, ident = ep.messages(kind, context), [], q["id"]
            for number in range(1, ep.max_calls + 1):
                require(sha(folder / "CONTEXT.txt") == digest, "Frozen reference context changed")
                generation = self.generate(messages, self.model.settings.test_tokens,
                    {"endpoint": "test", "condition": condition, "instance": instance, "phase": "test", "case": ident, "step": number})
                transition = ep.step(generation.final, usable=generation.closed)
                steps.append({"step": number, "call_folder": self.model.calls[-1]["folder"], "final": generation.final, **transition})
                save(folder / "cases" / ident / "STEPS.json", steps)
                messages.extend([{"role": "assistant", "content": generation.final},
                                 {"role": "user", "content": ep.observation_message(transition["observation"])}])
                if ep.done:
                    break
            require(ep.done, "Environment did not terminate within the call budget")
            row = {"id": ident, "instance": instance, "condition": condition, "category": categories.get(ident),
                   "model_calls": len(steps), "format_errors": sum(s["parse_error"] is not None for s in steps), **ep.grade()}
            save(folder / "cases" / ident / "RESULT.json", row)
            rows.append(row)
            self.case_rows.append(row)
            self.aggregate()
            current = [r for r in self.case_rows if r["condition"] == condition]
            print(f"[CASE] {condition}/{instance}/{ident} success={row['task_success']} optimal={row['success_and_optimal']} "
                  f"process={row['necessary_output_process_score']:.4f} | success={sum(r['task_success'] for r in current)}/{len(current)}", flush=True)
        result = {"status": "complete", **metrics(rows)}
        save(folder / "METRICS.json", result)
        return result

    def run(self):
        save(self.out / "CALL_LEDGER.json", self.model.calls)
        for condition in self.config["conditions"]:
            for instance in self.config["instances"]:
                folder = self.out / "conditions" / condition / "instances" / instance
                folder.mkdir(parents=True, exist_ok=False)
                self.progress(condition=condition, instance=instance, phase="prepare", case="", step="")
                if condition == "none":
                    kind, context = "none", ""
                elif condition == "given_rules":
                    kind, context = "rules", correct_rules(self.adapter, instance)
                else:
                    kind, context = "skill", self.extract(instance, condition, folder)
                    if context is None:
                        self.results.setdefault(instance, {})[condition] = {"status": "skipped_extraction_failed", "tested": 0,
                                                                          "skipped": self.planned[instance]}
                        self.aggregate()
                        continue
                self.results.setdefault(instance, {})[condition] = self.evaluate(instance, condition, folder, kind, context)
                self.aggregate()
        self.progress(phase="complete", case="", step="")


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
