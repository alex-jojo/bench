"""One actual local Qwen generation per P01 question, isolated on physical GPU1."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import traceback
import zipfile
from pathlib import Path

from .evaluate import score
from .legacy_english import english_trajectories, require_english
from .session import PredictionSession, read_questions
from skill_experiments.induction_prompts import induction_system
from .puzzle_prompts import RULE_GUIDE, given_rules_instruction, rule_context

GPU_INDEX = 1
GPU_UUID = "GPU-0a3e49a3-5130-66cd-7ba8-d10acd9d7521"
REPO_ROOT = Path(__file__).resolve().parents[1]
MODEL = str(REPO_ROOT / "storage/models/Qwen3-4B")
NO_RULES_NOTICE = "No hidden transition rules, skill, or historical examples are provided. Use the public information in this question."
SYSTEM = (
    "Predict the complete board after one operation. Submit exactly one JSON object as requested. "
    + NO_RULES_NOTICE + " Do not return tool calls or multiple answers.\n"
)
CONFIG = {"enable_thinking": True, "temperature": 0.6, "top_p": 0.95, "top_k": 20,
          "max_new_tokens": 4096, "do_sample": True, "use_cache": True, "seed": None}
TRAINING_TRACES = Path("public/training/TRAJECTORIES_20.md")
INDUCTION_SYSTEM = induction_system(
    "Check whether the clicked cell is 0 or 1 before the click. Even for the same glyph, clicking a 0 can affect neighboring cells differently from clicking a 1. Compare the board before and after each "
    "click and identify which cells changed. Describe each glyph's rule, its conditions, its behavior at the "
    "edges, and how to apply it to a new layout to predict the next board.",
    single=False,
)


def write(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def induction_messages(data):
    return [{"role": "system", "content": INDUCTION_SYSTEM},
            {"role": "user", "content": english_trajectories((Path(data) / TRAINING_TRACES).read_text(encoding="utf-8"))}]


def skill_context(skill):
    return "\nUse this skill learned from the training trajectories:\n" + skill + "\n"


def with_context(messages, context):
    if not context:
        return messages
    system, user = messages
    instruction = system["content"]
    if isinstance(context, dict):
        instruction = given_rules_instruction(instruction)
        payload = json.loads(user["content"])
        payload["rules"] = context
        user = {**user, "content": json.dumps(payload, ensure_ascii=False)}
        reference = RULE_GUIDE
    else:
        reference = context
    if instruction.count(NO_RULES_NOTICE) != 1:
        raise ValueError("Expected the direct prompt before adding a reference")
    return [{**system, "content": instruction.replace(NO_RULES_NOTICE, reference, 1)}, user]


def messages_for(data, case, context=""):
    initial = PredictionSession.load(data, case).initial()
    payload = {"layout": initial["layout"], "question": initial["question"]}
    return with_context([{"role": "system", "content": SYSTEM + initial["instruction"]},
                         {"role": "user", "content": json.dumps(payload, ensure_ascii=False)}], context)


def request_for(messages, generation=None):
    require_english(messages)
    return {"model": "Qwen3-4B", "messages": messages,
            "generation": dict(CONFIG if generation is None else generation)}


def split_native(content):
    """This local thinking template opens reasoning in the input prompt."""
    if not isinstance(content, str):
        raise ValueError("generated text must be a string")
    if content.count("</think>") == 1:
        reasoning, final = content.split("</think>", 1)
        if reasoning.startswith("<think>"):
            reasoning = reasoning[len("<think>"):]
        return reasoning.strip(), final.strip(), False
    # Never treat JSON inside unclosed reasoning as a submission.
    return content.removeprefix("<think>"), "", True


def prepare_request(folder, request, tokenizer):
    tokens = tokenizer.apply_chat_template(request["messages"], tokenize=True,
                                           add_generation_prompt=True, enable_thinking=True)
    if len(tokens) + request["generation"]["max_new_tokens"] > 16384:
        raise ValueError(f"request exceeds context budget: {folder.name}")
    write(folder / "request.json", request)
    write(folder / "input_token_ids.json", tokens)
    write(folder / "CALL_STATE.json", {"status": "prepared_not_sent", "attempt": 0})
    return len(tokens)


def generate_once(folder, tokenizer, model, torch):
    request = json.loads((folder / "request.json").read_text(encoding="utf-8"))
    require_english(request["messages"])
    inputs = tokenizer.apply_chat_template(request["messages"], tokenize=True, add_generation_prompt=True,
                                           enable_thinking=True, return_tensors="pt", return_dict=True)
    assert inputs["input_ids"][0].tolist() == json.loads((folder / "input_token_ids.json").read_text(encoding="utf-8"))
    inputs = {key: tensor.to("cuda:0") for key, tensor in inputs.items()}
    write(folder / "CALL_STATE.json", {"status": "started_no_retry", "attempt": 1})
    at = time.monotonic()
    generation = request["generation"]
    with torch.inference_mode():
        generated = model.generate(**inputs, max_new_tokens=generation["max_new_tokens"],
                                   do_sample=generation["do_sample"], temperature=generation["temperature"],
                                   top_p=generation["top_p"], top_k=generation["top_k"],
                                   use_cache=generation["use_cache"], pad_token_id=tokenizer.eos_token_id)
    prompt_tokens = inputs["input_ids"].shape[-1]
    tokens = generated[0, prompt_tokens:].tolist()
    content = tokenizer.decode(tokens, skip_special_tokens=True)
    raw = {"source": "actual_local_model_generate", "model": "Qwen3-4B", "physical_gpu_index": 1,
           "cuda_visible_devices": GPU_UUID, "generation": generation, "content": content, "token_ids": tokens,
           "prompt_tokens": prompt_tokens, "completion_tokens": len(tokens),
           "finish_reason": "length" if len(tokens) >= generation["max_new_tokens"] else "stop",
           "elapsed_seconds": round(time.monotonic() - at, 3)}
    write(folder / "raw_generation.json", raw)
    (folder / "raw_output.txt").write_text(content, encoding="utf-8")
    write(folder / "CALL_STATE.json", {"status": "response_saved", "attempt": 1})
    reasoning, final, incomplete = split_native(content)
    (folder / "separated_reasoning.txt").write_text(reasoning, encoding="utf-8")
    (folder / "separated_final_answer.txt").write_text(final, encoding="utf-8")
    if incomplete:
        (folder / "native_thinking_incomplete.txt").write_text(reasoning, encoding="utf-8")
    return raw, final, incomplete


def prepare_cases(out, tokenizer, manifest, baseline, context, message_builder=None):
    data = out / "provenance/data"
    questions = read_questions(data)
    total = manifest["planned_model_calls"]
    assert [q["id"] for q in questions] == [f"T{i:02d}" for i in range(1, total + 1)]
    comparisons = []
    if baseline:
        if not context:
            raise ValueError("--compare-to requires a supplied context")
        old = json.loads((baseline / "manifest.json").read_text(encoding="utf-8"))
        assert old["given_rules_provided"] is old["skill_provided"] is old["examples_provided"] is False
        for key in ("frozen_data_sha256", "generation", "physical_gpu_index", "cuda_visible_devices", "model_path", "parser"):
            assert manifest[key] == old[key], key
    preflight = []
    for q in questions:
        folder = out / "cases" / q["id"]
        builder = message_builder or messages_for
        request = request_for(builder(data, q["id"], context))
        if baseline:
            old_path = baseline / "cases" / q["id"] / "request.json"
            old_request = json.loads(old_path.read_text(encoding="utf-8"))
            old_request["messages"] = with_context(old_request["messages"], context)
            assert request == old_request, q["id"]
            comparisons.append({"id": q["id"], "baseline_request_sha256": digest(old_path)})
        count = prepare_request(folder, request, tokenizer)
        preflight.append({"id": q["id"], "prompt_tokens": count, "output_budget": 4096, "fits": True})
    write(out / "PREFLIGHT.json", {"source": "real_cpu_tokenizer", "model_calls": 0, "questions": preflight})
    if baseline:
        write(out / "CONTEXT_COMPARISON.json", {
            "baseline": str(baseline.resolve()), "only_rule_context_changed": manifest["given_rules_provided"],
            "only_skill_context_changed": manifest["skill_provided"], "cases": comparisons})
    return questions


def gpu_snapshot():
    raw = subprocess.check_output(["nvidia-smi", "--query-gpu=index,uuid,name,memory.used,memory.total,utilization.gpu",
                                   "--format=csv,noheader,nounits"], text=True)
    own = [line.strip().split(", ") for line in raw.splitlines() if line.split(",", 1)[0].strip() == str(GPU_INDEX)]
    if len(own) != 1 or own[0][1] != GPU_UUID:
        raise RuntimeError("physical GPU1 UUID mismatch")
    processes = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid,used_memory", "--format=csv,noheader,nounits"], text=True)
    occupants = [line.strip() for line in processes.splitlines() if line.split(",", 1)[0].strip() == GPU_UUID]
    return {"physical_gpu_index": GPU_INDEX, "uuid": GPU_UUID, "gpu": own[0], "compute_processes": occupants}


def audit_run(out, tokenizer=None):
    """Offline provenance and exact-action audit; no generation performed."""
    out = Path(out)
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    data = out / "provenance/data"
    assert manifest["source"] == "actual_local_model_generate"
    assert manifest["examples_provided"] is False
    assert not (manifest["skill_provided"] and manifest["given_rules_provided"])
    given_rules = rule_context(data) if manifest["given_rules_provided"] else ""
    if given_rules:
        assert json.loads((out / "GIVEN_RULES.txt").read_bytes()) == given_rules
        assert manifest["given_rules_sha256"] == digest(out / "GIVEN_RULES.txt")
    context = given_rules
    if manifest["skill_provided"]:
        folder = out / "extraction"
        req = json.loads((folder / "request.json").read_text(encoding="utf-8"))
        induction_generation = manifest.get("extraction_generation", CONFIG)
        assert req == request_for(induction_messages(data), induction_generation)
        comparison_file = out / "INDUCTION_COMPARISON.json"
        if comparison_file.exists():
            comparison = json.loads(comparison_file.read_text(encoding="utf-8"))
            previous_path = out / "INDUCTION_BASELINE_REQUEST.json"
            assert digest(previous_path) == comparison["baseline_request_sha256"]
            previous = json.loads(previous_path.read_text(encoding="utf-8"))
            previous["generation"]["max_new_tokens"] = induction_generation["max_new_tokens"]
            assert previous == req and comparison["only_extraction_output_budget_changed"]
        assert manifest["training_trace_sha256"] == digest(data / TRAINING_TRACES)
        raw = json.loads((folder / "raw_generation.json").read_text(encoding="utf-8"))
        call = json.loads((folder / "CALL_STATE.json").read_text(encoding="utf-8"))
        assert call == {"status": "response_saved", "attempt": 1}
        assert raw["source"] == "actual_local_model_generate" and raw["physical_gpu_index"] == 1
        assert raw["generation"] == induction_generation and raw["finish_reason"] == "stop"
        assert raw["completion_tokens"] == len(raw["token_ids"])
        tokens = json.loads((folder / "input_token_ids.json").read_text(encoding="utf-8"))
        assert raw["prompt_tokens"] == len(tokens)
        if tokenizer is not None:
            assert tokens == tokenizer.apply_chat_template(req["messages"], tokenize=True, add_generation_prompt=True, enable_thinking=True)
            assert raw["content"] == tokenizer.decode(raw["token_ids"], skip_special_tokens=True)
        reasoning, final, incomplete = split_native(raw["content"])
        assert not incomplete and final
        assert (folder / "raw_output.txt").read_text(encoding="utf-8") == raw["content"]
        assert (folder / "separated_reasoning.txt").read_text(encoding="utf-8") == reasoning
        assert (folder / "separated_final_answer.txt").read_text(encoding="utf-8") == final
        skill_path = out / "SKILL.md"
        assert skill_path.read_bytes() == raw["content"].split("</think>", 1)[1].encode("utf-8")
        assert digest(skill_path) == manifest["skill_sha256"]
        context = skill_context(skill_path.read_bytes().decode("utf-8"))
    assert manifest["physical_gpu_index"] == GPU_INDEX and manifest["cuda_visible_devices"] == GPU_UUID
    assert manifest["generation"] == CONFIG and manifest["api_retries"] == manifest["case_retries"] == 0
    gpu = json.loads((out / "gpu_before_loading.json").read_text(encoding="utf-8"))
    runtime = json.loads((out / "runtime.json").read_text(encoding="utf-8"))
    assert gpu["uuid"] == GPU_UUID and gpu["physical_gpu_index"] == 1 and not gpu["compute_processes"]
    assert runtime["physical_gpu_index"] == 1 and runtime["cuda_visible_devices"] == GPU_UUID
    for rel, expected in manifest["frozen_data_sha256"].items():
        assert digest(data / rel) == expected
    for name, expected in manifest["code_sha256"].items():
        assert digest(out / "provenance/code" / name) == expected
    predictions, rows = [], []
    for q in read_questions(data):
        folder = out / "cases" / q["id"]
        req = json.loads((folder / "request.json").read_text(encoding="utf-8"))
        assert req == request_for(messages_for(data, q["id"], context))
        raw = json.loads((folder / "raw_generation.json").read_text(encoding="utf-8"))
        assert raw["source"] == "actual_local_model_generate" and raw["physical_gpu_index"] == 1
        assert raw["generation"] == CONFIG and raw["completion_tokens"] == len(raw["token_ids"])
        call = json.loads((folder / "CALL_STATE.json").read_text(encoding="utf-8"))
        assert call["status"] == "response_saved" and call["attempt"] == 1
        tokens = json.loads((folder / "input_token_ids.json").read_text(encoding="utf-8"))
        assert len(tokens) == raw["prompt_tokens"]
        if tokenizer is not None:
            assert tokens == tokenizer.apply_chat_template(req["messages"], tokenize=True, add_generation_prompt=True, enable_thinking=True)
            assert raw["content"] == tokenizer.decode(raw["token_ids"], skip_special_tokens=True)
        assert (folder / "raw_output.txt").read_text(encoding="utf-8") == raw["content"]
        reasoning, final, incomplete = split_native(raw["content"])
        assert (folder / "separated_reasoning.txt").read_text(encoding="utf-8") == reasoning
        assert (folder / "separated_final_answer.txt").read_text(encoding="utf-8") == final
        state = json.loads((folder / "RESULT.json").read_text(encoding="utf-8"))
        assert state["incomplete_native_thinking"] == incomplete
        if incomplete or not final:
            assert state["prediction"] is None and state["observation"] is None
            if incomplete:
                assert (folder / "native_thinking_incomplete.txt").read_text(encoding="utf-8") == reasoning
        else:
            session = PredictionSession.load(data, q["id"])
            observation = session.submit_text(final)
            assert observation == state["observation"] and session.prediction == state["prediction"]
            predictions.append({"id": q["id"], **(session.prediction or {})})
        rows.append(state)
    total = manifest["planned_model_calls"]
    assert len(rows) == total
    saved = [json.loads(line) for line in (out / "predictions.jsonl").read_text(encoding="utf-8").splitlines()]
    assert predictions == saved
    metrics = score(data, predictions, source="actual_local_model_generate")
    recorded = json.loads((out / "METRICS.json").read_text(encoding="utf-8"))
    for key, value in metrics.items():
        assert recorded[key] == value, key
    assert recorded["actual_model_calls"] == total
    assert recorded["extraction_calls"] == manifest["extraction_calls"] == int(manifest["skill_provided"])
    assert recorded["native_thinking_incomplete"] == sum(x["incomplete_native_thinking"] for x in rows)
    assert recorded["truncated"] == sum(x["finish_reason"] == "length" for x in rows)
    assert recorded["completion_tokens_total"] == sum(x["completion_tokens"] for x in rows)
    context_check = "independent_given_rules_context_reconstruction" if given_rules else "independent_no_rules_context_reconstruction"
    if manifest["skill_provided"]:
        context_check = "training_only_induction_and_frozen_skill_only_test_reconstruction"
    return {"status": "passed", "source": "offline_actual_run_audit", "actual_responses_checked": total,
            context_check: True, "exact_raw_final_submission_replay": True,
            "native_reasoning_separation": True, "tokenizer_roundtrip_checked": tokenizer is not None,
            "frozen_data_and_code_hashes_checked": True, "correct": metrics["correct"], "total": total}


def run(args):
    started = time.monotonic()
    out, data = args.out.resolve(), args.data.resolve()
    if out.exists():
        raise FileExistsError("choose a fresh output; do not duplicate a previous trial")
    if not args.dry_run and os.environ.get("CUDA_VISIBLE_DEVICES") != GPU_UUID:
        raise RuntimeError("set CUDA_VISIBLE_DEVICES to the explicitly authorized physical GPU1 UUID")
    total = json.loads((data / "manifest.json").read_text(encoding="utf-8"))["test_questions"]
    if type(total) is not int or total < 1:
        raise ValueError("dataset must specify a positive test question count")
    out.mkdir(parents=True)
    shutil.copytree(data, out / "provenance/data")
    code = Path(__file__).resolve().parent
    (out / "provenance/code").mkdir(parents=True)
    code_hashes = {}
    for path in sorted(code.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts:
            relative = path.relative_to(code)
            target = out / "provenance/code" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            code_hashes[relative.as_posix()] = digest(path)
    from skill_experiments import induction_prompts
    shared_prompt = Path(induction_prompts.__file__).resolve()
    relative = shared_prompt.relative_to(REPO_ROOT)
    target = out / "provenance/code" / relative
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(shared_prompt, target)
    code_hashes[relative.as_posix()] = digest(shared_prompt)
    frozen_data = {p.relative_to(data).as_posix(): digest(p) for p in sorted(data.rglob("*")) if p.is_file()}
    given_rules = rule_context(out / "provenance/data") if args.given_rules else ""
    if given_rules:
        write(out / "GIVEN_RULES.txt", given_rules)
    condition = "given_rules_no_skill_no_examples" if given_rules else "no_rules_no_skill_no_examples"
    if args.induce_skill:
        condition = "one_shot_induced_skill_only"
    manifest = {"source": "prepared_no_inference" if args.dry_run else "actual_local_model_generate",
                "condition": condition,
                "given_rules_provided": bool(given_rules),
                "given_rules_sha256": digest(out / "GIVEN_RULES.txt") if given_rules else None,
                "skill_provided": False, "examples_provided": False, "extraction_calls": 0,
                "model": "Qwen3-4B", "model_path": args.model_path, "physical_gpu_index": GPU_INDEX,
                "cuda_visible_devices": GPU_UUID, "user_gpu_override": "user explicitly requested gpu1 in this trial",
                "generation": CONFIG, "max_model_len": 16384, "planned_model_calls": total,
                "api_retries": 0, "case_retries": 0, "independent_context_per_question": True,
                "data_path": str(data), "code_sha256": code_hashes, "frozen_data_sha256": frozen_data,
                "pid": os.getpid(), "cwd": str(Path.cwd()), "parser": "strict_next_state_only_v2"}
    write(out / "manifest.json", manifest)
    write(out / "progress.json", {"status": "cpu_preflight", "completed": 0, "planned": total, "actual_model_calls": 0})
    from transformers import AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(args.model_path, local_files_only=True, trust_remote_code=False)
    if args.induce_skill:
        folder = out / "extraction"
        induction_generation = {**CONFIG, "max_new_tokens": args.extraction_max_tokens}
        manifest["extraction_generation"] = induction_generation
        request = request_for(induction_messages(out / "provenance/data"), induction_generation)
        if args.compare_induction_to:
            previous_path = args.compare_induction_to / "extraction/request.json"
            previous = json.loads(previous_path.read_text(encoding="utf-8"))
            previous["generation"]["max_new_tokens"] = args.extraction_max_tokens
            assert previous == request
            shutil.copyfile(previous_path, out / "INDUCTION_BASELINE_REQUEST.json")
            write(out / "INDUCTION_COMPARISON.json", {
                "baseline": str(args.compare_induction_to.resolve()),
                "baseline_request_sha256": digest(previous_path),
                "only_extraction_output_budget_changed": True,
                "extraction_output_budget": args.extraction_max_tokens})
        count = prepare_request(folder, request, tokenizer)
        write(folder / "PREFLIGHT.json", {"source": "real_cpu_tokenizer", "model_calls": 0,
                                           "prompt_tokens": count, "output_budget": args.extraction_max_tokens, "fits": True})
        manifest["training_trace_sha256"] = digest(out / "provenance/data" / TRAINING_TRACES)
        write(out / "manifest.json", manifest)
    else:
        questions = prepare_cases(out, tokenizer, manifest, args.compare_to, given_rules)
    if args.dry_run:
        write(out / "progress.json", {"status": "prepared_no_inference", "completed": 0, "planned": total, "actual_model_calls": 0})
        print(json.dumps({"status": "prepared_no_inference", "checked": 1 if args.induce_skill else total, "model_calls": 0}), flush=True)
        return
    gpu = gpu_snapshot()
    write(out / "gpu_before_loading.json", gpu)
    if gpu["compute_processes"]:
        raise RuntimeError("GPU1 acquired a compute occupant; inference not started")
    write(out / "progress.json", {"status": "loading_model_gpu1", "completed": 0, "planned": total, "actual_model_calls": 0})
    import torch
    import transformers
    from transformers import AutoModelForCausalLM
    assert torch.cuda.device_count() == 1
    torch.set_num_threads(4)
    torch.cuda.set_device(0)
    torch.cuda.set_per_process_memory_fraction(0.85, 0)
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    model = AutoModelForCausalLM.from_pretrained(args.model_path, torch_dtype=dtype, device_map={"": 0},
                                               low_cpu_mem_usage=True, attn_implementation="sdpa",
                                               local_files_only=True, trust_remote_code=False).eval()
    write(out / "runtime.json", {"torch": torch.__version__, "transformers": transformers.__version__,
                                  "dtype": str(dtype), "physical_gpu_index": 1, "cuda_visible_devices": GPU_UUID,
                                  "process_cuda_device": 0, "gpu_name": torch.cuda.get_device_name(0),
                                  "model_generation_defaults": model.generation_config.to_dict()})
    if args.induce_skill:
        write(out / "progress.json", {"status": "extracting_skill", "completed": 0, "planned": total,
                                      "actual_model_calls": 0, "extraction_calls": 1})
        manifest["extraction_calls"] = 1
        write(out / "manifest.json", manifest)
        raw, final, incomplete = generate_once(out / "extraction", tokenizer, model, torch)
        if incomplete or not final or raw["finish_reason"] != "stop":
            raise RuntimeError("first extraction did not return a complete final skill")
        skill_path = out / "SKILL.md"
        skill_path.write_bytes(raw["content"].split("</think>", 1)[1].encode("utf-8"))
        manifest["skill_provided"] = True
        manifest["skill_sha256"] = digest(skill_path)
        write(out / "manifest.json", manifest)
        context = skill_context(skill_path.read_bytes().decode("utf-8"))
        questions = prepare_cases(out, tokenizer, manifest, args.compare_to, context)
    predictions, results, actual_calls = [], [], 0
    for q in questions:
        ident = q["id"]
        folder = out / "cases" / ident
        actual_calls += 1
        write(out / "progress.json", {"status": "waiting_model", "current_case": ident, "completed": len(results),
                                      "planned": total, "actual_model_calls": actual_calls,
                                      "elapsed_seconds": round(time.monotonic() - started, 2)})
        raw, final, incomplete = generate_once(folder, tokenizer, model, torch)
        prediction = observation = None
        if not incomplete and final:
            session = PredictionSession.load(out / "provenance/data", ident)
            observation = session.submit_text(final)
            prediction = session.prediction
            predictions.append({"id": ident, **(prediction or {})})
        result = {"id": ident, "prediction": prediction, "observation": observation,
                  "incomplete_native_thinking": incomplete, "missing_final": not bool(final),
                  "format_error": bool(observation and not observation["recorded"]),
                  "completion_tokens": raw["completion_tokens"], "finish_reason": raw["finish_reason"], "elapsed_seconds": raw["elapsed_seconds"]}
        write(folder / "RESULT.json", result)
        results.append(result)
        write(out / "progress.json", {"status": "running", "completed": len(results), "planned": total,
                                      "actual_model_calls": actual_calls,
                                      "valid_submissions": sum(x["prediction"] is not None for x in results),
                                      "missing": sum(x["missing_final"] for x in results),
                                      "format_errors": sum(x["format_error"] for x in results),
                                      "elapsed_seconds": round(time.monotonic() - started, 2)})
        print(json.dumps({"completed": len(results), "planned": total, "case": ident,
                          "valid_submission": prediction is not None, "completion_tokens": raw["completion_tokens"]}), flush=True)
    (out / "predictions.jsonl").write_text("".join(json.dumps(p, ensure_ascii=False) + "\n" for p in predictions), encoding="utf-8")
    # Gold is loaded after the generation attempts have ended.
    metrics = score(out / "provenance/data", predictions, source="actual_local_model_generate")
    metrics.update(actual_model_calls=actual_calls, extraction_calls=manifest["extraction_calls"], api_retries=0, case_retries=0,
                   native_thinking_incomplete=sum(x["incomplete_native_thinking"] for x in results),
                   truncated=sum(x["finish_reason"] == "length" for x in results),
                   completion_tokens_total=sum(x["completion_tokens"] for x in results),
                   completion_tokens_min=min(x["completion_tokens"] for x in results),
                   completion_tokens_max=max(x["completion_tokens"] for x in results),
                   elapsed_seconds=round(time.monotonic() - started, 3), physical_gpu_index=1)
    write(out / "METRICS.json", metrics)
    write(out / "LOCAL_AUDIT.json", audit_run(out, tokenizer))
    label = "Qwen skill induced from twenty trajectories" if args.induce_skill else "Full rules" if given_rules else "No rules"
    lines = [f"# P01 Qwen3-4B：{label}", "",
             f"Correct: {metrics['correct']}/{total}. Missing: {metrics['missing_predictions']}. Invalid: {metrics['invalid_predictions']}.",
             "Physical GPU 1, native thinking enabled. Each question starts a fresh generation without raw training trajectories.", "",
             "|Case|Prediction|Gold|Result|", "|---|---|---|---|"]
    for case in metrics["cases"]:
        lines.append(f"|{case['id']}|{case['predicted']}|{case['gold']}|{'correct' if case['correct'] else case['status'] if case['status'] != 'submitted' else 'incorrect'}|")
    (out / "SUMMARY.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    outputs = [f"# {total} generations with native reasoning and final answers", ""]
    for q in questions:
        folder = out / "cases" / q["id"]
        outputs += [f"## {q['id']}: {q['before']} click {q['action']}", "", "### Native reasoning", "",
                    (folder / "separated_reasoning.txt").read_text(encoding="utf-8"), "", "### Final answer", "",
                    (folder / "separated_final_answer.txt").read_text(encoding="utf-8"), ""]
    (out / f"OUTPUTS_{total}.md").write_text("\n".join(outputs), encoding="utf-8")
    write(out / "progress.json", {"status": "complete", "completed": total, "planned": total, "actual_model_calls": actual_calls,
                                  "correct": metrics["correct"], "elapsed_seconds": metrics["elapsed_seconds"]})
    archive = out.parent / (out.name + ".zip")
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(out.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(out))
    write(out / "FINALIZED.json", {"archive": str(archive), "sha256": digest(archive), "bytes": archive.stat().st_size,
                                    "actual_model_calls": total, "extraction_calls": manifest["extraction_calls"],
                                    "correct": metrics["correct"], "total": total})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=REPO_ROOT / "data/p01_state_prediction_v1")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--model-path", default=MODEL)
    parser.add_argument("--dry-run", action="store_true")
    condition = parser.add_mutually_exclusive_group()
    condition.add_argument("--given-rules", action="store_true")
    condition.add_argument("--induce-skill", action="store_true")
    parser.add_argument("--extraction-max-tokens", type=int, default=4096, choices=range(1, 8193), metavar="1-8192")
    parser.add_argument("--compare-induction-to", type=Path)
    parser.add_argument("--compare-to", type=Path)
    args = parser.parse_args()
    existed_before = args.out.exists()
    try:
        run(args)
    except Exception as exc:
        if not existed_before and args.out.exists():
            write(args.out / "FATAL.json", {"error": str(exc), "traceback": traceback.format_exc(),
                                            "no_automatic_retry": True})
        raise


if __name__ == "__main__":
    main()
