"""Inference-only JSON-lines worker. Reads actor messages and returns model outputs."""

import argparse
import base64
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import time


def emit(obj):
    print(json.dumps(obj, ensure_ascii=True, separators=(",", ":")), flush=True)


def write_atomic(path, obj):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=True, separators=(",", ":")), encoding="utf-8")
    tmp.replace(path)


def incoming(mailbox, torch):
    if mailbox is None:
        for line in sys.stdin:
            yield None, json.loads(line)
        return
    turn = 1
    while (mailbox / f"response-{turn:02}.json").exists():
        turn += 1
    if turn > 1:
        previous = json.loads((mailbox / f"response-{turn-1:02}.json").read_bytes())
        for key, setter in (("cuda", torch.cuda.set_rng_state), ("cpu", torch.set_rng_state)):
            setter(torch.tensor(list(base64.b64decode(previous["rng"][key])), dtype=torch.uint8))
    while True:
        source = mailbox / f"request-{turn:02}.json"
        deadline = time.monotonic() + 3600
        while not source.is_file():
            if (mailbox / "STOP").exists():
                return
            if time.monotonic() >= deadline:
                raise TimeoutError("No request received in one hour")
            time.sleep(2)
        print(f"Generating turn {turn}", file=sys.stderr, flush=True)
        yield mailbox / f"response-{turn:02}.json", json.loads(source.read_bytes())
        turn += 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True, type=Path)
    parser.add_argument("--settings", required=True, type=Path)
    parser.add_argument("--gpu", required=True, type=int)
    parser.add_argument("--seed", required=True, type=int)
    parser.add_argument("--mailbox", type=Path)
    args = parser.parse_args()
    query = ["nvidia-smi", "-i", str(args.gpu), "--format=csv,noheader"]
    uuid = subprocess.check_output(query + ["--query-gpu=uuid"], text=True).strip()
    if subprocess.check_output(query + ["--query-compute-apps=pid"], text=True).strip():
        raise RuntimeError("Selected GPU is already in use")
    os.environ.update(CUDA_DEVICE_ORDER="PCI_BUS_ID", CUDA_VISIBLE_DEVICES=uuid,
                      HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1", TOKENIZERS_PARALLELISM="false")
    import torch
    import transformers
    from transformers import AutoModelForCausalLM, AutoTokenizer
    from skill_experiments.model import split_response

    settings = json.loads(args.settings.read_text())["settings"]
    if settings["model"] != "Qwen3-4B" or not settings["enable_thinking"]:
        raise ValueError("Expected Qwen3-4B with thinking enabled")
    torch.set_num_threads(4)
    torch.manual_seed(args.seed)
    torch.cuda.manual_seed_all(args.seed)
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    tok = AutoTokenizer.from_pretrained(args.model, local_files_only=True, padding_side="left")
    if tok.pad_token_id is None:
        tok.pad_token = tok.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model, local_files_only=True, torch_dtype=dtype,
                device_map={"": 0}, low_cpu_mem_usage=True, attn_implementation="sdpa").eval()
    eos = model.generation_config.eos_token_id
    stops = {eos} if isinstance(eos, int) else set(eos)
    header = {"model": str(args.model.resolve()), "settings": settings, "seed": args.seed,
          "host": socket.gethostname(), "gpu": args.gpu, "gpu_uuid": uuid, "pid": os.getpid(),
          "gpu_name": torch.cuda.get_device_name(0), "torch": torch.__version__, "dtype": str(dtype),
          "transformers": transformers.__version__, "backend": "Transformers SDPA"}
    if args.mailbox:
        write_atomic(args.mailbox / "header.json", header)
    else:
        emit(header)
    with torch.inference_mode():
        for destination, messages in incoming(args.mailbox, torch):
            ids = [tok.apply_chat_template(m, tokenize=True, add_generation_prompt=True, enable_thinking=True)
                   for m in messages]
            if max(map(len, ids)) + settings["test_tokens"] > settings["context_window"]:
                raise ValueError("Context limit exceeded")
            batch = tok.pad({"input_ids": ids}, padding=True, return_tensors="pt",
                            return_attention_mask=True).to("cuda:0")
            output = model.generate(**batch, do_sample=True, temperature=settings["temperature"],
                        top_p=settings["top_p"], top_k=settings["top_k"], max_new_tokens=settings["test_tokens"],
                        use_cache=True, pad_token_id=tok.pad_token_id)
            records = []
            for prompt, row in zip(ids, output[:, batch["input_ids"].shape[1]:].tolist()):
                end = next((i + 1 for i, token in enumerate(row) if token in stops), len(row))
                tokens = row[:end]
                finish = "stop" if tokens[-1] in stops and end < settings["test_tokens"] else "length"
                raw = tok.decode(tokens, skip_special_tokens=True)
                _, final, closed = split_response({"choices": [{"message": {"content": raw}}]})
                records.append({"raw": raw, "final": final, "usable": closed and finish == "stop",
                                "finish": finish, "prompt_tokens": len(prompt), "completion_tokens": len(tokens),
                                "completion_ids": tokens})
            if destination is None:
                emit(records)
            else:
                rng = {"cuda": torch.cuda.get_rng_state(), "cpu": torch.get_rng_state()}
                write_atomic(destination, {"records": records, "rng": {
                    k: base64.b64encode(v.numpy().tobytes()).decode("ascii") for k, v in rng.items()}})


if __name__ == "__main__":
    main()
