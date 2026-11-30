"""OFFLINE_ONLY fixtures shared by tests; never benchmark data or model results."""
import contextlib
import importlib.util
import hashlib
import json
import os
from pathlib import Path
import socket
import tempfile
import unittest
from unittest.mock import patch

from .adapters import read
from . import skillrefiner
from .model import ContextLimit, IncompleteSkill, save
from .pipeline import Pipeline, observation_message

ROOT = Path(__file__).resolve().parents[2]


def temporary_directory(prefix="pipeline-offline-"):
    return tempfile.TemporaryDirectory(prefix=prefix, dir=os.environ.get("PIPELINE_TEST_TMPDIR"))


@contextlib.contextmanager
def offline():
    with patch.object(socket.socket, "connect", side_effect=AssertionError("network forbidden in offline tests")):
        yield


def upstream_path():
    return Path(os.environ.get("TRACE2SKILL_TEST_SOURCE", str(ROOT / "baselines/upstream/Trace2Skill"))).resolve()


def verified_upstream(test):
    path = upstream_path()
    if not (path / "analysis/report_parsing.py").is_file():
        raise unittest.SkipTest("Set TRACE2SKILL_TEST_SOURCE to a clean pinned Trace2Skill checkout")
    from email_classification_env.mail_trace2skill_upstream import verify_upstream
    with offline():
        module = verify_upstream(path)  # Same clean revision check used by real runs.
    return path, module


def parser_module(test):
    path, _ = verified_upstream(test)
    spec = importlib.util.spec_from_file_location("pipeline_offline_report_parser", path / "analysis/report_parsing.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def optional_directory(test, variable):
    value = os.environ.get(variable)
    if not value:
        raise unittest.SkipTest("Optional historical regression: set " + variable)
    path = Path(value)
    if not path.is_dir():
        raise ValueError(variable + " must name an existing directory")
    return path


def response(text, budget, *, closed=True):
    content = "<think>OFFLINE_ONLY deterministic stub" + ("</think>" + text if closed else "")
    return {"model": "Qwen3-4B", "choices": [{"message": {"content": content}, "finish_reason": "stop" if closed else "length"}],
            "usage": {"prompt_tokens": 17, "completion_tokens": 50 if closed else budget,
                      "total_tokens": 67 if closed else budget + 17}}


def jsonl(path, rows):
    save(path, "".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows))


def mail_fixture(root, instances=("MX01",), questions=3):
    root = Path(root)
    for instance in instances:
        folder = root / "instances" / instance
        def observation(ident):
            return {"task": "OFFLINE_ONLY classify this synthetic email.", "email_count": 1, "feedback_mode": "classification_correctness_only_v1",
                    "terminal": False, "email": {"id": ident, "subject": "OFFLINE_ONLY fixture", "body": "Synthetic unit-test input."}}
        rows = []
        for n in range(1, 21):
            ident = f"H{n:02d}"
            rows.append({"id": ident, "source": "synthetic_author_action_with_correctness_only_offline_replay",
                         "model_calls": 0, "contains_native_thinking": False, "task_success": n % 2 == 1, "synthetic": True, "is_real_model_rollout": False,
                         "fixture": "OFFLINE_ONLY", "initial_observation": observation(ident),
                         "steps": [{"action": {"name": "submit_priority", "arguments": {"email_id": ident, "priority": "P1" if n % 2 else "P2",
                                    "reason": "OFFLINE_ONLY label"}}, "observation": {"recorded": True, "terminal": True,
                                    "email_id": ident, "label_correct": n % 2 == 1, "task_success": n % 2 == 1}}]})
        jsonl(folder / "training20/trajectories.jsonl", rows)
        save(folder / "training20/LABEL_CONTRACT.json", {"schema": "mixed_correctness_only_synthetic_v1",
             "trajectory_sha256": hashlib.sha256((folder / "training20/trajectories.jsonl").read_bytes()).hexdigest(),
             "successes": 10, "failures": 10, "public_feedback_version": "classification_correctness_only_v1"})
        ids = [f"T{n:02d}" for n in range(1, questions + 1)]
        jsonl(folder / "test12/public/questions.jsonl", [{"id": ident, "initial_observation": observation(ident)} for ident in ids])
        save(folder / "test12/author/answer_key.json", {"answers": [{"id": ident, "correct_label": "P1"} for ident in ids]})
        save(folder / "author/policy.md", "OFFLINE_ONLY fixture: assign P1 to each synthetic fixture email.\n")
    return root


def pr01_case(number=1):
    profile = {"settlement_region": "overseas" if number % 2 else "domestic", "settlement_channel": "direct",
               "data_access": "personal" if number % 3 else "none", "onsite_service": False, "supplier_tier": "standard"}
    facts = {"A": {"applicant_name": "OFFLINE_ONLY", "credential_name": "OFFLINE_ONLY"},
             "B": {"applicant_entity_id": "U1", "account_owner_entity_id": "U1"},
             "C": {"certificate_number": "C1", "issuer_verified": True, "valid_on_application_date": True},
             "D": {"applicant_entity_id": "U1", "authorized_entity_id": "U1", "signature_verified": True},
             "E": {"terms_present": ["purpose_limitation", "access_control", "deletion"]},
             "F": {"applicant_entity_id": "U1", "employer_entity_id": "U1", "qualification_valid": True}}
    if number % 2:
        facts["A"]["credential_name"] = "OFFLINE_ONLY mismatch"
    handles = {c: "M" + str(i) for i, c in enumerate("ABCDEF", 1)}
    return {"application": {"application_id": "P" + str(number), "supplier_name": "OFFLINE_ONLY", "profile": profile,
                            "material_handles": handles},
            "materials": {handles[c]: {"check_id": c, "facts": facts[c]} for c in handles}}


def pr01_script(case, policy, *, training=False, successful=True):
    from parallel_review_env.suite import PolicySession, required_checks
    session = PolicySession(case, policy, training=training, budget=12)
    initial, steps, report = session.initial(), [], []
    ident = case["application"]["application_id"]
    checks = sorted(required_checks(case["application"]["profile"], policy))
    for check in checks if successful else checks[:-1]:
        action = {"tool": "inspect", "arguments": {"application_id": ident, "check_id": check}}
        event = session.step(action["tool"], action["arguments"])
        steps.append({"action": action, "observation": event})
        report.append({k: event["observation"][k] for k in ("check_id", "finding", "evidence_id")})
    decision = "approve" if all(r["finding"] == "consistent" for r in report) else "request_changes"
    action = {"tool": "submit_report", "arguments": {"application_id": ident, "report": {"checks": report, "decision": decision}}}
    steps.append({"action": action, "observation": session.step(action["tool"], action["arguments"])})
    return initial, steps, {"task_success": session.evaluation()["task_success"], "termination_reason": session.termination_reason}


def pr01_fixture(root, instances=("PR01",), questions=3):
    root = Path(root)
    save(root / "FEEDBACK_MODE.json", {"mode": "hidden"})
    save(root / "IDENTIFIERS.json", {"identifier_format": "pr01_native_short_ids_v1"})
    for index, instance in enumerate(instances):
        folder = root / "instances" / instance
        policy = {"settlement": "S1" if index % 2 == 0 else "S2", "data": "E1", "onsite": "F1"}
        save(folder / "private/policy.json", policy)
        rows = []
        for n in range(1, 21):
            initial, steps, outcome = pr01_script(pr01_case(n), policy, training=True, successful=n <= 10)
            rows.append({"id": f"R{n:02d}", "task_id": "OFFLINE_ONLY", "source": "OFFLINE_ONLY synthetic environment replay",
                         "initial": initial, "steps": steps, "outcome": outcome})
        jsonl(folder / "public/training/trajectories.jsonl", rows)
        qs = []
        for n in range(1, questions + 1):
            ident, case = f"Q{n:02d}", pr01_case(n)
            initial, _, _ = pr01_script(case, policy)
            qs.append({"id": ident, "initial": initial})
            save(folder / "private/cases" / (ident + ".json"), case)
        jsonl(folder / "public/test/questions.jsonl", qs)
        save(folder / "public/tools.json", qs[0]["initial"]["tools"])
    return root


def puzzle_fixture(root, instances=("P01", "P07")):
    from state_prediction_env.instances import PuzzleInstance
    root = Path(root)
    for instance in instances:
        model, folder = PuzzleInstance.load(instance), root / instance
        tiles = [{"button": b, "row": i // 3 + 1, "column": i % 3 + 1, "glyph": model.layout[i]} for i, b in enumerate("ABCDEFGHI")]
        layout = {"instance_id": instance, "rows": 3, "columns": 3, "state_order": "ABCDEFGHI", "tiles": tiles}
        save(folder / "public/layout.json", layout)
        save(folder / "public/test/instruction.md", "OFFLINE_ONLY predict one next board.\n")
        qs = [{"id": f"T{i:02d}", "instance_id": instance, "before": format(i * 17, "09b"), "button": "ABCDEFGHI"[(i - 1) % 9]} for i in range(1, 13)]
        jsonl(folder / "public/test/questions.jsonl", qs)
        save(folder / "private/author_config.json", model.config)
        save(folder / "private/answers.json", {q["id"]: {"next_state": model.predict(q["before"], q["button"]),
             "diagnostics": {"glyph": model.layout["ABCDEFGHI".index(q["button"])],
                             "transition": "OFFLINE_ONLY_" + model.layout["ABCDEFGHI".index(q["button"])]}} for q in qs})
        traces = []
        for n in range(1, 21):
            before, button = format(n, "09b"), "ABCDEFGHI"[(n - 1) % 9]
            after = model.predict(before, button)
            traces.append({"id": f"H{n:02d}", "source": "OFFLINE_ONLY synthetic environment replay", "terminal_reward": int(n <= 10),
                           "steps": [{"before": before, "button": button, "after": after}],
                           "recorded_goal": after if n <= 10 else "".join("1" if c == "0" else "0" for c in after)})
        save(folder / "public/training/learner_pack.json", {"instance_id": instance, "rows": 3, "columns": 3,
             "number_of_colors": 2, "tiles": tiles, "learning_task": {"fixture": "OFFLINE_ONLY", "click_budget": 10}, "trajectories": traces})
    return root


def reference_text(adapter, metadata):
    """Author-only mock transport: these references never enter induction inputs."""
    instance, ident = metadata["instance"], metadata["case"]
    if adapter.name in ("mail_mixed", "mail_mixed_minimal"):
        return json.dumps({"thought": "OFFLINE_ONLY", "action": {"name": "submit_priority", "arguments": {
            "email_id": ident, "priority": "P1", "reason": "OFFLINE_ONLY fixture"}}})
    if adapter.name == "puzzle":
        answer = read(adapter.root(instance) / "private/answers.json")[ident]
        return json.dumps({"next_state": answer["next_state"]})
    case = read(adapter.root(instance) / "private/cases" / (ident + ".json"))
    policy = read(adapter.root(instance) / "private/policy.json")
    _, steps, _ = pr01_script(case, policy)
    return json.dumps(steps[metadata["step"] - 1]["action"])


class OfflinePipeline(Pipeline):
    """Exercise archived transcript replay with the tests' in-memory transport."""

    def evaluate(self, instance, condition, folder, kind, context, *, question_context=None):
        if self.model.actual or self.shared_test is not None:
            raise AssertionError("This fixture accepts offline transports only.")
        refinement_metadata = {}
        if condition == "skillrefiner":
            refinement_metadata = skillrefiner.verified_refinement(folder / "refinement", self.adapter, instance, (context,),
                                            require_actual=self.model.actual)
        questions = self.adapter.questions(instance)
        if question_context is None:
            save(folder / "CONTEXT.txt", context)
        context_hash = hashlib.sha256(context.encode("utf-8")).hexdigest()
        if (folder / "SKILL.md").is_file():
            if hashlib.sha256((folder / "SKILL.md").read_bytes()).hexdigest() != context_hash:
                raise RuntimeError("frozen skill bytes changed")
        results = []
        creation_failures = []
        for question in questions:
            ident = question["id"]
            context_path = folder / "CONTEXT.txt"
            if question_context is not None:
                try:
                    context = question_context(question)
                except (ContextLimit, IncompleteSkill) as exc:
                    save(folder / "cases" / ident / "CREATION_ERROR.json",
                         {"case": ident, "tested": False, "reason": str(exc)})
                    creation_failures.append(ident)
                    continue
                context_path = folder / "cases" / ident / "TASK_SKILL.md"
                save(context_path, context)
                context_hash = hashlib.sha256(context.encode("utf-8")).hexdigest()
            session = self.adapter.session(instance, question)
            messages = session.messages(kind, context)
            # Validate the task template and observations separately from a generated skill.
            language_messages = (session.messages(kind, "Skill reference")
                                 if condition == "skillrefiner" else None)
            steps = []
            self.progress(condition=condition, instance=instance, phase="test", current_case=ident)
            for index in range(1, session.max_calls + 1):
                if hashlib.sha256(context_path.read_bytes()).hexdigest() != context_hash:
                    raise RuntimeError("reference context changed during evaluation")
                result = self.model.generate(messages, self.settings.test_tokens,
                    {"endpoint": "test", "instance": instance, "condition": condition, "phase": "test", "case": ident, "step": index},
                    language_messages=language_messages)
                transition = session.step(result.final, usable=result.closed)
                steps.append({"step": index, "final": result.final, **transition})
                save(folder / "cases" / ident / "STEPS.json", steps)
                # Native reasoning is archived, but never replayed as future history.
                messages.extend([{"role": "assistant", "content": result.final},
                                 {"role": "user", "content": observation_message(session, transition["observation"])}])
                if language_messages is not None:
                    language_messages = [messages[-1]]
                if session.done:
                    break
            if not session.done:
                raise RuntimeError("environment failed to terminate within its declared call budget")
            grade = session.grade()
            if self.adapter.name == "workflow_dependency":
                grade["success"] = grade["task_success"]
            case_result = {"id": ident, **grade, "model_calls": len(steps),
                           "format_errors": sum(row["parse_error"] is not None for row in steps)}
            save(folder / "cases" / ident / "RESULT.json", case_result)
            results.append(case_result)
        correct = sum(r["success"] for r in results)
        metrics = {"status": "complete", "correct": correct, "total": len(results),
                   "accuracy": correct / len(results) if results else None, "test_model_calls": sum(r["model_calls"] for r in results),
                   "format_errors": sum(r["format_errors"] for r in results)}
        if creation_failures:
            metrics.update(status="partial", planned=len(questions), failed_cases=creation_failures,
                           skipped_tests=len(creation_failures))
        if results and all("process_rate" in row for row in results):
            metrics["mean_process_rate"] = sum(r["process_rate"] for r in results) / len(results)
            metrics["full_process_cases"] = sum(r["process_rate"] == 1 for r in results)
        if results and all("report_partial_score" in row for row in results):
            metrics["mean_report_partial_score"] = sum(r["report_partial_score"] for r in results) / len(results)
            metrics["report_score_version"] = results[0]["report_score_version"]
        if results and all("answer_success" in row for row in results):
            metrics["answer_correct"] = sum(r["answer_success"] for r in results)
            metrics["answer_accuracy"] = metrics["answer_correct"] / len(results)
            metrics["initial_points"] = sum(r["initial_points"] for r in results)
            metrics["new_process_points"] = sum(r["process_points"] for r in results)
            metrics["zero_reward_calls"] = sum(r["zero_reward_calls"] for r in results)
        if results and all("test_group" in row for row in results):
            metrics["test_groups"] = {}
            for group in sorted({row["test_group"] for row in results}):
                selected = [row for row in results if row["test_group"] == group]
                metrics["test_groups"][group] = {
                    "correct": sum(row["success"] for row in selected), "total": len(selected),
                    "answer_correct": sum(row["answer_success"] for row in selected),
                    "model_calls": sum(row["model_calls"] for row in selected)}
        if results and all("transition" in row for row in results):
            metrics["transition_groups"] = {}
            for group in sorted({row["transition"] for row in results}):
                selected = [row for row in results if row["transition"] == group]
                passed = sum(row["success"] for row in selected)
                metrics["transition_groups"][group] = {"correct": passed, "total": len(selected), "accuracy": passed / len(selected)}
        metrics.update(refinement_metadata)
        save(folder / "METRICS.json", metrics)
        return metrics
