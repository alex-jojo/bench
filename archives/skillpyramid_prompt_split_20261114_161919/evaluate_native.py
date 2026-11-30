"""Score a frozen Puzzle, PR, or Workflow pyramid on its twelve official test episodes."""
import english_driver as driver
import hashlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import patch
from creation_inputs import AUTHORING_PROTOCOL, make_creation_inputs
from skill_experiments.model import IncompleteSkill


def _signature(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


class LocalCalls:
    """Supply the two model methods used by the historical driver, via in-process Qwen."""
    def __init__(self, model, folder, save, read, update):
        self.model, self.folder = model, folder
        self.save, self.read, self.update = save, read, update
        self.calls = []
        self.stages = []

    def request(self, name, messages, infer):
        messages = self.model.prepare_messages(messages, authoring=not name.startswith("test_"))
        path = self.folder / "local_calls" / (name + ".json")
        if path.is_file():
            record = self.read(path)
            if record["messages"] != messages:
                raise ValueError(f"Checkpoint prompt differs at {path}")
        else:
            final, usable = infer()
            self.model.raise_if_failed()
            if not isinstance(final, str):
                raise TypeError(f"Expected a decoded local model response at {path}")
            record = {"messages": messages, "final": final, "usable": usable}
            self.save(path, record)
        self.calls.append({"folder": str(path), "phase": name})
        return record

    def generate(self, prompt, system_prompt=None):
        stage = json.loads(prompt)["stage"]
        self.stages.append(stage)
        self.update(phase="skill_create/" + stage)
        messages = ([{"role": "system", "content": system_prompt}] if system_prompt else [])
        messages.append({"role": "user", "content": prompt})
        result = self.request(stage, messages, lambda: (self.model.generate(prompt, system_prompt), True))
        if not result["final"].strip():
            raise IncompleteSkill(f"Empty final text for {stage}")
        return result["final"]

    def answer(self, messages, budget, metadata):
        if budget != 4096 or metadata["endpoint"] != "test":
            raise ValueError(f"Unexpected request from episode grader: {metadata}")
        def infer():
            final = self.model.answer(messages)
            return final, self.model.last_answer_usable
        record = self.request(f"test_{metadata['step']:02}", messages, infer)
        return SimpleNamespace(final=record["final"], closed=record["usable"])


def summarize(environment, rows, key):
    scored = [row for row in rows if row["tested"]]
    grades = [row["grade"] for row in scored]
    field = {"puzzle": "success", "pr01_suite": "success", "workflow_dependency": "task_success"}[environment]
    if any(row["success"] != row["grade"][field] for row in scored):
        raise ValueError(f"{key}: recorded success disagrees with the episode grade")
    correct = sum(grade[field] for grade in grades)
    count = len(scored)
    status = "running"
    if len(rows) == 12:
        status = "complete" if count == 12 else "partial"
    result = {
        "key": key, "status": status,
        "planned": 12, "processed": len(rows), "tested": count,
        "correct": correct, "accuracy": correct / count if count else None,
        "skipped": len(rows) - count, "pending": 12 - len(rows),
        "test_model_calls": sum(row["model_calls"] for row in rows),
    }
    if environment == "puzzle":
        return result
    if environment == "pr01_suite":
        if any(grade["report_score_version"] != "pr01_report_noextra_v3" for grade in grades):
            raise ValueError(f"{key}: incompatible PR grading version")
        metrics = ("report_partial_score", "process_rate")
    else:
        result["success_and_optimal"] = sum(grade["success_and_optimal"] for grade in grades)
        metrics = ("success_and_optimal", "necessary_output_process_score", "qualified_call_efficiency")
    for metric in metrics:
        result["mean_" + metric] = sum(grade[metric] for grade in grades) / count if count else None
    return result


def evaluate_instance(*, item, api, pyramid, native_config, local_model,
                      output, check=None, on_progress=None):
    """Evaluate one group, checkpointing native creation and each environment step."""
    from offline_skill_pyramid.case_creation import create_case_skill
    from skill_experiments.model import save
    from local_inference import LocalContextLimit, LocalIncompleteSkill

    env, iid, key = item["environment"], item["instance"], item["key"]
    if env not in driver.PREFIX or key != f"{env}/{iid}":
        raise ValueError(f"Unsupported environment or instance key: {key}")
    adapter = driver.adapter_for(item)
    questions = list(adapter.questions(iid))
    prefix = "Q" if env == "pr01_suite" else "T"
    if sorted(q["id"] for q in questions) != [f"{prefix}{n:02}" for n in range(1, 13)]:
        raise ValueError(f"{key}: the adapter did not load the twelve official case IDs")

    output = Path(output).resolve()
    pyramid = Path(pyramid).resolve(strict=True)
    config = api.load_config(native_config) if isinstance(native_config, (str, Path)) else native_config
    frozen = driver.tree(pyramid)
    if not any(name.startswith("L") and name.endswith("/SKILL.md") for name in frozen):
        raise ValueError(f"{key}: no generated skill nodes in {pyramid}")
    output.mkdir(parents=True, exist_ok=True)
    creation_protocol = AUTHORING_PROTOCOL if env == "pr01_suite" else driver.PROTOCOL
    input_record = {
        "instance": key, "data": str(item["data"]), "driver": str(Path(driver.__file__).resolve()),
        "pyramid": str(pyramid), "pyramid_files": frozen, "public_input_snapshot": str(driver.PUBLIC), "public_snapshot_sha256": driver.PUBLIC_SHA,
        "cases": [q["id"] for q in questions], "retrieval_backend": "bm25", "top_k": 5,
        "creation_calls_per_scored_case": 2, "creation_protocol": creation_protocol,
    }
    manifest = output / "EVALUATION_INPUT.json"
    if manifest.is_file() and driver.read(manifest) != input_record:
        raise ValueError(f"{key}: saved evaluation belongs to different inputs")
    save(manifest, input_record)
    pyramid_hash = _signature(frozen)
    rows, ledger = [], []

    class Progress:
        def update(self, **event):
            event.update(key=key, processed=len(rows), planned=12)
            save(output / "EVAL_PROGRESS.json", event)
            if on_progress is not None:
                on_progress(event)

    state = Progress()
    verify_inputs = check if check is not None else lambda: None
    qid = None
    case_calls = None
    try:
        for question in questions:
            verify_inputs()
            qid = question["id"]
            folder = output / "cases" / qid
            path = folder / "RESULT.json"
            baseline_input = driver.verified_public(adapter, item, question)
            public_sha = _signature(baseline_input)
            inputs = make_creation_inputs(driver, adapter, item, question, baseline_input)
            signature = _signature([creation_protocol, key, qid, public_sha, inputs, pyramid_hash])
            creation_path = folder / "CREATION_INPUT.json"
            if creation_path.is_file() and driver.read(creation_path) != inputs:
                raise ValueError(f"{key}/{qid}: stored creation inputs differ from the current protocol")
            if path.is_file() and driver.read(path).get("signature") == signature:
                row = driver.read(path)
                case_ledger = driver.read(folder / "LOCAL_CALLS.json")
            else:
                if path.is_file() and driver.read(path).get("signature") is not None:
                    raise ValueError(f"{key}/{qid}: saved case belongs to different inputs")
                case_calls = LocalCalls(local_model, folder, save, driver.read,
                                        lambda **event: state.update(case=qid, **event))
                save(creation_path, inputs)
                # save=False avoids writing a second native directory on restart.
                # Both first-stage responses are persisted before root-level case scoring.
                try:
                    with patch.object(api, "_build_prompt_model", return_value=case_calls):
                        created = create_case_skill(api,
                            **inputs, output_root=folder / "native_creation", pyramid_root=pyramid,
                            retrieval_backend="bm25", top_k=5, config=config, save=False,
                        )
                except (LocalContextLimit, LocalIncompleteSkill, IncompleteSkill) as exc:
                    row = {"key": key, "id": qid, "tested": False, "status": "skipped_creation",
                           "reason": str(exc), "error_type": type(exc).__name__,
                           "phase": case_calls.stages[-1], "model_calls": 0}
                else:
                    local_model.raise_if_failed()
                    skill = created.skill.content
                    if case_calls.stages != ["FRAMEWORK_CONSTRUCTION", "DETAIL_INSTANTIATION"] or not skill.strip():
                        raise ValueError(f"{key}/{qid}: native two-stage skill creation failed")
                    save(folder / "CREATION_RESULT.json", created.to_dict())
                    save(folder / "TASK_SKILL.md", skill)
                    save(folder / "TASK_SKILL_FROZEN.json", {"sha256": driver.sha(folder / "TASK_SKILL.md")})
                    # The historical driver owns multi-step feedback and termination.
                    recorded = SimpleNamespace(generate=case_calls.answer, calls=case_calls.calls,
                                               settings=SimpleNamespace(test_tokens=4096))
                    try:
                        row = driver.execute_case(adapter, item, question, skill, recorded,
                                                  folder, state, verify_inputs)
                    except LocalContextLimit as exc:
                        # The first test prompt can exceed budget after inserting its task skill.
                        # A later failure involves a partially executed episode; preserve it for diagnosis.
                        if any(call["phase"].startswith("test_") for call in case_calls.calls):
                            raise
                        row = {"key": key, "id": qid, "tested": False, "status": "skipped_context_limit",
                               "reason": str(exc), "error_type": type(exc).__name__,
                               "phase": "test", "model_calls": 0}
                row["signature"] = signature
                row["english_public_input_sha256"] = public_sha
                row["creation_input_sha256"] = _signature(inputs)
                case_ledger = case_calls.calls
                save(folder / "LOCAL_CALLS.json", case_ledger)
                save(path, row)
            if driver.tree(pyramid) != frozen:
                raise ValueError(f"{key}: the generated collection changed during evaluation")
            ledger.extend({"id": qid, **entry} for entry in case_ledger)
            case_calls = None
            rows.append(row)
            result = summarize(env, rows, key)
            save(output / "INSTANCE_RESULT.json", result)
            save(output / "CALL_LEDGER.json", ledger)
            state.update(status=result["status"], phase="case_saved", case=qid)
        return {**result, "cases": rows}
    except Exception as error:
        state.update(status="interrupted", phase="evaluation", case=qid, error=str(error))
        if case_calls is not None:
            ledger.extend({"id": qid, **entry} for entry in case_calls.calls)
        save(output / "CALL_LEDGER.json", ledger)
        raise
