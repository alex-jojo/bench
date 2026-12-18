"""Replay saved first model outputs and exact request contexts without inference."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .public_rules import skill_rules
from .trace2skill import analysis_messages

from .adapters import create_adapter, read
from .model import Settings, configured_response, hashes, save
from .pipeline import concatenate, observation_message


def audit_run(root, counter, *, evaluator_data=None):
    root = Path(root)
    manifest = read(root / "manifest.json")
    if hashes(root / "provenance/data") != manifest["data_sha256"]:
        raise ValueError("frozen input data changed")
    if hashes(Path(__file__).resolve().parent) != manifest["source_sha256"]:
        raise ValueError("pipeline source changed; use the matching frozen code for replay")
    for path, expected in {**manifest["prompt_sources_sha256"], **manifest.get("environment_sources_sha256", {}),
                           **manifest.get("trace_adapter_sources_sha256", {})}.items():
        if hashlib.sha256(Path(path).read_bytes()).hexdigest() != expected:
            raise ValueError("environment prompt source changed")
    data = root / "provenance/data"
    if "evaluator_data_sha256" in manifest:
        data = Path(evaluator_data or manifest["evaluator_data"])
        if not data.is_dir() or hashes(data) != manifest["evaluator_data_sha256"]:
            raise ValueError("Controlled evaluator dataset does not match the frozen hashes")
    adapter = create_adapter(manifest["environment"], data, manifest.get("environment_prompt_dir") or None)
    settings = Settings(**manifest["settings"])
    ledger = read(root / "CALL_LEDGER.json")
    responses, test_calls = {}, {}
    for row in ledger:
        folder = root / row["folder"]
        request, raw, state = read(folder / "request.json"), read(folder / "raw_response.json"), read(folder / "CALL_STATE.json")
        assert state["status"] == "response_saved" and state["attempt"] == 1
        expected_config = {"model": settings.model, "temperature": settings.temperature, "top_p": settings.top_p,
                           "top_k": settings.top_k, "stream": False, "chat_template_kwargs": {"enable_thinking": settings.enable_thinking}}
        assert all(request[key] == value for key, value in expected_config.items())
        assert raw["usage"]["prompt_tokens"] == counter(request["messages"]) == state["input_tokens"]
        assert raw["usage"]["total_tokens"] == raw["usage"]["prompt_tokens"] + raw["usage"]["completion_tokens"]
        assert 0 < raw["usage"]["completion_tokens"] <= request["max_tokens"] == state["output_budget"]
        if row["endpoint"] == "extraction":
            budget = (settings.trace_budget(row["phase"]) if row["condition"] == "trace2skill" else
                      settings.individual_tokens if row["condition"] == "qwen_twenty" else settings.extraction_tokens)
            assert request["max_tokens"] == budget
        reasoning, final, closed = configured_response(raw, settings.enable_thinking)
        assert (folder / "final.txt").read_bytes() == final.encode("utf-8")
        assert (folder / "native_reasoning.txt").read_bytes() == reasoning.encode("utf-8")
        responses[row["folder"]] = (request, final, closed)
        if row["endpoint"] == "test":
            test_calls.setdefault((row["instance"], row["condition"], row["case"]), []).append(row)
        elif row["phase"].startswith("induction/"):
            trace = row["phase"].split("/", 1)[1]
            expected = adapter.induction_messages(row["instance"], None if trace == "all20" else trace)
            assert request["messages"] == expected
        elif row["phase"].startswith("analysis/"):
            ident = row["phase"].split("/", 1)[1]
            record = next(e for e in adapter.training(row["instance"]) if adapter.training_id(e) == ident)
            assert request["messages"] == analysis_messages(adapter.analysis_messages(record), skill_rules(adapter, row["instance"]))
    results = read(root / "RESULTS.json")
    case_count = 0
    comparison_turns = 0
    for instance, conditions in results.items():
        for condition, metrics in conditions.items():
            folder = root / "conditions" / condition / "instances" / instance
            if metrics["status"] == "extraction_failed":
                assert not list((folder / "cases").glob("*/RESULT.json"))
                assert not any(k[0:2] == (instance, condition) for k in test_calls)
                continue
            context = (folder / "CONTEXT.txt").read_bytes().decode("utf-8")
            if condition in ("direct", "given_rules", "direct20"):
                kind = {"direct": "none", "given_rules": "rules", "direct20": "experiences"}[condition]
                from experiments.baseline_suites import adapter_reference
                expected = adapter_reference(adapter, instance, condition)
                assert context == expected
            else:
                kind = "skill"
                assert context.encode("utf-8") == (folder / "SKILL.md").read_bytes()
                assert hashlib.sha256(context.encode()).hexdigest() == read(folder / "FROZEN.json")["sha256"]
                if condition == "seed_only":
                    assert context == adapter.seed()
                elif condition == "skillrefiner":
                    from .skillrefiner import load_skill
                    assert context == load_skill(folder / "refinement", adapter, instance,
                                                 require_actual=manifest["source"] == "actual_model_api",
                                                 expected_protocol=manifest.get("skillrefiner_protocol"))
                elif condition == "qwen_twenty":
                    skills = [(adapter.training_id(row), (folder / "individual_skills" / (adapter.training_id(row) + ".md")).read_bytes().decode("utf-8")) for row in adapter.training(instance)]
                    assert context == concatenate(skills)
                    for ident, text in skills:
                        call, = [r for r in ledger if r["instance"] == instance and r["condition"] == condition and r["phase"] == "induction/" + ident]
                        assert text == responses[call["folder"]][1]
                elif condition == "qwen_one":
                    call, = [r for r in ledger if r["instance"] == instance and r["condition"] == condition and r["phase"] == "induction/all20"]
                    assert context == responses[call["folder"]][1]
                else:
                    bundle_path = folder / "trace2skill/SKILL_BUNDLE.json"
                    if bundle_path.is_file():
                        from email_classification_env.mail_trace2skill_upstream import directory_context
                        assert hashes(folder / "trace2skill/skill") == read(bundle_path)["files_sha256"]
                        assert directory_context(folder / "trace2skill/skill") == context.encode("utf-8")
            if metrics["status"] == "extracted":
                assert condition == "qwen_twenty" and metrics["planned"] == 0
                assert not (folder / "evaluation").exists()
                assert not any(k[:2] == (instance, condition) for k in test_calls)
                continue
            if manifest.get("evaluation_protocol"):
                from experiments.baseline_replay import replay
                from experiments.baseline_suites import Suite, adapter_family
                suite = Suite(adapter_family(adapter), instance, adapter=adapter)
                contexts = dict.fromkeys(suite.questions, context if kind == "skill" else "")
                for qid in contexts:
                    skill_file = folder / "cases" / qid / "TASK_SKILL.md"
                    if skill_file.is_file():
                        contexts[qid] = skill_file.read_bytes().decode("utf-8")
                recorded = replay(suite, condition, contexts, folder / "evaluation")
                assert all(metrics[key] == recorded[key] for key in recorded)
                case_count += recorded["total"]
                comparison_turns += recorded["test_model_calls"]
                continue
            correct, total_calls, partial_scores = 0, 0, []
            for question in adapter.questions(instance):
                session = adapter.session(instance, question)
                messages = session.messages(kind, context)
                saved_steps = read(folder / "cases" / question["id"] / "STEPS.json")
                calls = test_calls[(instance, condition, question["id"])]
                assert len(calls) == len(saved_steps)
                for row, saved in zip(calls, saved_steps):
                    request, final, closed = responses[row["folder"]]
                    assert request["messages"] == messages and request["max_tokens"] == settings.test_tokens
                    event = session.step(final, usable=closed)
                    assert saved == {"step": len(messages) // 2, "final": final, **event}
                    messages.extend([{"role": "assistant", "content": final},
                                     {"role": "user", "content": observation_message(session, event["observation"])}])
                assert session.done
                grade = session.grade()
                if adapter.name == "workflow_dependency":
                    grade["success"] = grade["task_success"]
                saved_result = read(folder / "cases" / question["id"] / "RESULT.json")
                assert all(saved_result[k] == value for k, value in grade.items())
                correct += grade["success"]
                if "report_partial_score" in grade: partial_scores.append(grade["report_partial_score"])
                total_calls += len(calls)
                case_count += 1
            assert metrics["correct"] == correct and metrics["total"] == len(adapter.questions(instance))
            assert metrics["test_model_calls"] == total_calls
            if partial_scores:
                assert metrics["mean_report_partial_score"] == sum(partial_scores) / len(partial_scores)
    aggregate = read(root / "AGGREGATE.json")
    for condition, item in aggregate.items():
        rows = [conditions.get(condition, {}) for conditions in results.values()]
        statuses = ("complete", "partial") if manifest.get("evaluation_protocol") else ("complete",)
        completed = [row for row in rows if row.get("status") in statuses and row["total"]]
        assert item["correct"] == sum(row["correct"] for row in completed)
        assert item["tested"] == sum(row["total"] for row in completed)
        assert item["skipped_tests"] == sum(row.get("skipped_tests", 0) for row in rows)
        assert item["extraction_failed_instances"] == sum(row.get("status") == "extraction_failed" for row in rows)
        if completed and all("mean_report_partial_score" in row for row in completed):
            assert item["mean_report_partial_score"] == sum(row["mean_report_partial_score"] * row["total"] for row in completed) / item["tested"]
    report = {"passed": True, "calls_replayed": len(ledger), "cases_replayed": case_count,
              "first_raw_outputs_and_exact_contexts": True, "data_and_prompt_hashes_checked": True,
              "shared_evaluation_turns_replayed": comparison_turns, "new_model_calls": 0}
    save(root / "AUDIT.json", report)
    return report
