"""Run independent report build or refresh episodes on one GPU."""

import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import socket
import subprocess

from .adapter import RULE_FORMATS, get_suite
from .core import ROOT, read_json


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


def summary(episodes):
    grades = {case: ep.grade() for case, ep in episodes.items() if ep.done}
    return {"total": len(episodes), "completed": len(grades),
            "successful": sum(g["task_success"] for g in grades.values()),
            "optimal": sum(g["success_and_optimal"] for g in grades.values()), "grades": grades}


def turn_batches(episodes, batch_size):
    round_number = 0
    while pending := [case for case, ep in episodes.items() if not ep.done]:
        round_number += 1
        for start in range(0, len(pending), batch_size):
            yield round_number, pending[start:start + batch_size]


def run(args):
    suite = get_suite(args.mode)
    questions = suite.questions(args.instance)
    order_set = suite.order_set(args.instance)
    episodes = {q["id"]: suite.session(args.instance, q) for q in questions}
    prompt_args = ()
    if args.condition == "given_rules":
        prompt_args = ("rules", suite.reference(args.instance, args.rules_format))

    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from skill_experiments.model import split_response

    query = ["nvidia-smi", "-i", str(args.gpu), "--format=csv,noheader"]
    uuid = subprocess.check_output(query + ["--query-gpu=uuid"], text=True).strip()
    if not uuid.startswith("GPU-") or os.environ.get("CUDA_VISIBLE_DEVICES") != uuid:
        raise RuntimeError("Select the physical GPU by its complete CUDA_VISIBLE_DEVICES UUID")
    active = subprocess.check_output(query + ["--query-compute-apps=pid"], text=True).strip()
    if torch.cuda.device_count() != 1 or (active and args.shared_memory_mib is None):
        raise RuntimeError(f"Expected one visible GPU and exclusive use unless capped; active compute PIDs: {active}")
    if args.batch_size < 1:
        raise ValueError("Batch size must be positive")
    fraction = 0.9
    if args.shared_memory_mib is not None:
        free, total = map(int, subprocess.check_output(
            ["nvidia-smi", "-i", str(args.gpu), "--query-gpu=memory.free,memory.total",
             "--format=csv,noheader,nounits"], text=True).strip().split(","))
        if args.shared_memory_mib <= 0 or free < args.shared_memory_mib + 2048:
            raise RuntimeError(f"Insufficient free memory for shared allocation: {free} MiB")
        fraction = args.shared_memory_mib / total
    settings = read_json(args.settings)["settings"]
    if settings["model"] != "Qwen3-4B" or not settings["enable_thinking"]:
        raise ValueError("Expected the workshop Qwen3-4B native thinking profile")
    args.out.mkdir(parents=True, exist_ok=False)
    torch.set_num_threads(4)
    torch.manual_seed(args.seed)
    torch.cuda.manual_seed_all(args.seed)
    torch.cuda.set_per_process_memory_fraction(fraction)
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    tokenizer = AutoTokenizer.from_pretrained(args.model_path, local_files_only=True, padding_side="left")
    tokenizer.padding_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model_path, local_files_only=True, torch_dtype=dtype,
                 device_map={"": 0}, low_cpu_mem_usage=True, attn_implementation="sdpa").eval()
    eos = model.generation_config.eos_token_id
    eos = {eos} if isinstance(eos, int) else set(eos)
    if prompt_args:
        save(args.out / "rules.json", {"kind": "rules", "content": prompt_args[1]})
    histories = {case: ep.messages(*prompt_args, rules_format=args.rules_format) for case, ep in episodes.items()}
    artifacts = suite.artifacts()
    save(args.out / "manifest.json", {"condition": args.condition, "order_set": order_set, "instance": args.instance,
        "model": str(args.model_path.resolve()),
        "rules_format": args.rules_format if args.condition == "given_rules" else None,
        "settings": settings, "seed": args.seed, "host": socket.gethostname(), "pid": os.getpid(),
        "backend": "Transformers SDPA, left-padded independent episodes", "dtype": str(dtype),
        "torch": str(torch.__version__), "transformers": transformers.__version__, "physical_gpu": args.gpu,
        "gpu_uuid": uuid, "gpu_name": torch.cuda.get_device_name(0),
        "batch_size": args.batch_size, "shared_allocator_cap_mib": args.shared_memory_mib,
        "fixture_hashes": {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in artifacts}})
    save(args.out / "progress.json", summary(episodes))
    with torch.inference_mode():
        for round_number, pending in turn_batches(episodes, args.batch_size):
            ids = [tokenizer.apply_chat_template(histories[c], tokenize=True, add_generation_prompt=True,
                                                 enable_thinking=True) for c in pending]
            if max(map(len, ids)) + settings["test_tokens"] > settings["context_window"]:
                raise RuntimeError("Context budget exceeded")
            for case in pending:
                save(args.out / case / f"request-{round_number:02}.json", histories[case])
            print(f"round {round_number}: generating {len(pending)} independent actions ({', '.join(pending)})", flush=True)
            batch = tokenizer.pad({"input_ids": ids}, padding=True, return_tensors="pt",
                                  return_attention_mask=True).to("cuda:0")
            output = model.generate(**batch, do_sample=True, temperature=settings["temperature"],
                top_p=settings["top_p"], top_k=settings["top_k"], max_new_tokens=settings["test_tokens"],
                use_cache=True, pad_token_id=tokenizer.eos_token_id)
            tokens = output[:, batch["input_ids"].shape[1]:].tolist()
            for case, prompt_ids, row in zip(pending, ids, tokens):
                end = next((i + 1 for i, token in enumerate(row) if token in eos), len(row))
                produced = row[:end]
                finish = "stop" if produced[-1] in eos and end < settings["test_tokens"] else "length"
                raw = tokenizer.decode(produced, skip_special_tokens=True)
                _, final, closed = split_response({"choices": [{"message": {"content": raw}}]})
                usable = closed and finish == "stop"
                ep = episodes[case]
                step = ep.step(final, usable=usable)
                save(args.out / case / f"step-{round_number:02}.json", {"raw": raw, "final": final,
                     "usable": usable, "finish": finish, "prompt_tokens": len(prompt_ids),
                     "completion_tokens": end, "completion_ids": produced, "transition": step})
                histories[case].extend([{"role": "assistant", "content": final},
                    {"role": "user", "content": ep.observation_message(step["observation"])}])
                if ep.done:
                    save(args.out / case / "grade.json", ep.grade())
            save(args.out / "progress.json", summary(episodes))

    actions = Counter()
    for q in questions:
        case = q["id"]
        check = suite.session(args.instance, q)
        messages = check.messages(*prompt_args, rules_format=args.rules_format)
        for path in sorted((args.out / case).glob("step-*.json")):
            record = read_json(path)
            if read_json(path.with_name(path.name.replace("step-", "request-"))) != messages:
                raise RuntimeError(f"Prompt replay mismatch in {case}")
            step = check.step(record["final"], usable=record["usable"])
            if step != record["transition"]:
                raise RuntimeError(f"Transition replay mismatch in {case}")
            actions[step["observation"]["operation"]["status"]] += 1
            messages.extend([{"role": "assistant", "content": record["final"]},
                             {"role": "user", "content": check.observation_message(step["observation"])}])
        if check.grade() != read_json(args.out / case / "grade.json"):
            raise RuntimeError(f"Grade replay mismatch in {case}")
    result = summary(episodes)
    result.update(status="complete", order_set=order_set, replay_verified=True, action_statuses=dict(actions),
                  model_calls=sum(actions.values()))
    save(args.out / "results.json", result)
    print(f"complete: {result['successful']}/{result['total']} accepted", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("build", "refresh", "grouped"), default="build")
    parser.add_argument("--instance", default="R01")
    parser.add_argument("--model-path", type=Path, required=True)
    parser.add_argument("--settings", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--gpu", type=int, required=True)
    parser.add_argument("--condition", choices=("direct", "given_rules"), default="direct")
    parser.add_argument("--rules-format", choices=RULE_FORMATS, default="workshop",
                        help="System and reference prompt profile for the given-rules condition.")
    parser.add_argument("--seed", type=int, default=20261117)
    parser.add_argument("--batch-size", type=int, default=12)
    parser.add_argument("--shared-memory-mib", type=int, help="Cap the PyTorch allocator when sharing the selected GPU.")
    run(parser.parse_args())
