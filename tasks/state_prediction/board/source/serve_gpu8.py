"""Qwen service on one explicitly selected physical GPU."""
from __future__ import annotations
import argparse
import json
import os
import sys
import subprocess
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[4]
GPU_INDICES = {"GPU-d99127f6-763c-4d97-9405-e6028683bfe9": 6,
               "GPU-b45a1a4c-64fd-77fd-92ad-69ad42649dd8": 8}
GPU_UUID = os.environ.get("CUDA_VISIBLE_DEVICES")
if "BENCH_GPU_INDEX" in os.environ:
    GPU_INDEX = int(os.environ["BENCH_GPU_INDEX"])
    if GPU_INDEX < 0:
        raise ValueError("BENCH_GPU_INDEX must be a non-negative physical index")
    selected_uuid = subprocess.check_output(
        ["nvidia-smi", "-i", str(GPU_INDEX), "--query-gpu=uuid", "--format=csv,noheader"],
        text=True,
    ).strip()
    if not selected_uuid.startswith("GPU-") or len(selected_uuid.splitlines()) != 1:
        raise ValueError("Could not identify the requested physical GPU")
    if GPU_UUID not in (None, str(GPU_INDEX), selected_uuid):
        raise ValueError("BENCH_GPU_INDEX conflicts with CUDA_VISIBLE_DEVICES")
    GPU_UUID = os.environ["CUDA_VISIBLE_DEVICES"] = selected_uuid
else:
    if GPU_UUID not in GPU_INDICES:
        raise SystemExit("Select a configured GPU by UUID or set BENCH_GPU_INDEX")
    GPU_INDEX = GPU_INDICES[GPU_UUID]
MODEL_PATH = WORKSPACE / "storage/models/Qwen3-4B"
if not Path.cwd().resolve().is_relative_to(WORKSPACE):
    raise SystemExit("Run the service from the bench checkout")
import torch
import transformers
from transformers import AutoModelForCausalLM, AutoTokenizer

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=18008)
    parser.add_argument("--max-model-len", type=int, default=32768)
    parser.add_argument("--max-output-tokens", type=int, choices=(8192, 16384), default=8192)
    parser.add_argument("--state-file", type=Path, required=True)
    args = parser.parse_args()
    storage = (WORKSPACE / "storage").resolve()
    if not args.state_file.resolve().is_relative_to(storage) or args.state_file.exists():
        raise ValueError("use a fresh state file under the benchmark media directory")
    if torch.cuda.device_count() != 1:
        raise RuntimeError("Expected exactly one visible GPU")
    torch.set_num_threads(4)
    torch.cuda.set_device(0)
    torch.cuda.set_per_process_memory_fraction(0.85, 0)
    dtype = torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
    print(json.dumps({"event": "loading", "model": str(MODEL_PATH), "gpu_uuid": GPU_UUID,
                      "gpu_name": torch.cuda.get_device_name(0), "dtype": str(dtype)}), flush=True)
    tokenizer = AutoTokenizer.from_pretrained(str(MODEL_PATH), local_files_only=True, trust_remote_code=False)
    model = AutoModelForCausalLM.from_pretrained(
        str(MODEL_PATH), torch_dtype=dtype, device_map={"": 0}, low_cpu_mem_usage=True,
        attn_implementation="sdpa", local_files_only=True, trust_remote_code=False).eval()
    lock = threading.Lock()
    state = {"status": "ready", "model": "Qwen3-4B", "model_path": str(MODEL_PATH),
             "physical_gpu_index": GPU_INDEX, "cuda_visible_devices": GPU_UUID, "process_cuda_device": 0,
             "gpu_name": torch.cuda.get_device_name(0), "dtype": str(dtype),
             "enable_thinking_default": False, "max_model_len": args.max_model_len,
             "max_output_tokens": args.max_output_tokens, "effective_top_k": 20,
             "torch_version": torch.__version__, "transformers_version": transformers.__version__,
             "host": "127.0.0.1", "port": args.port, "pid": os.getpid(),
             "loaded_memory_mib": round(torch.cuda.memory_allocated(0) / 1024**2),
             "runtime": "Transformers SDPA serial local pilot server"}
    class Handler(BaseHTTPRequestHandler):
        def send_json(self, status, obj):
            data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/health":
                self.send_json(200, state)
            elif self.path == "/v1/models":
                self.send_json(200, {"object": "list", "data": [{"id": "Qwen3-4B", "object": "model", "owned_by": "local"}]})
            else:
                self.send_json(404, {"error": "not found"})

        def do_POST(self):
            if self.path != "/v1/chat/completions":
                self.send_json(404, {"error": "not found"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 2_000_000:
                    raise ValueError("invalid request size")
                body = json.loads(self.rfile.read(length))
                if body.get("model") not in ("Qwen3-4B", str(MODEL_PATH)):
                    raise ValueError("this endpoint serves Qwen3-4B only")
                if body.get("stream", False):
                    raise ValueError("streaming is not implemented in the pilot server")
                messages = body["messages"]
                if not isinstance(messages, list) or not messages:
                    raise ValueError("messages must be a nonempty list")
                if any(not isinstance(m, dict) or m.get("role") not in ("system", "user", "assistant") or
                       not isinstance(m.get("content"), str) for m in messages):
                    raise ValueError("messages need supported roles and text content")
                max_tokens = body.get("max_tokens", 512)
                if type(max_tokens) is not int or not 1 <= max_tokens <= args.max_output_tokens:
                    raise ValueError(f"max_tokens must be between 1 and {args.max_output_tokens}")
                kwargs = body.get("chat_template_kwargs", {})
                thinking = kwargs.get("enable_thinking", False)
                if type(thinking) is not bool:
                    raise ValueError("enable_thinking must be boolean")
                temperature = float(body.get("temperature", 0))
                if not 0 <= temperature <= 2:
                    raise ValueError("temperature must be between 0 and 2")
                inputs = tokenizer.apply_chat_template(
                    messages, tokenize=True, add_generation_prompt=True, enable_thinking=thinking,
                    return_tensors="pt", return_dict=True)
                prompt_tokens = inputs["input_ids"].shape[-1]
                if prompt_tokens + max_tokens > args.max_model_len:
                    raise ValueError(f"context budget exceeded: {prompt_tokens}+{max_tokens}>{args.max_model_len}")
                started = time.perf_counter()
                with lock, torch.inference_mode():
                    inputs = {name: tensor.to("cuda:0") for name, tensor in inputs.items()}
                    generation = {"max_new_tokens": max_tokens, "do_sample": temperature > 0,
                                  "pad_token_id": tokenizer.eos_token_id, "use_cache": True}
                    if temperature > 0:
                        generation.update(temperature=temperature, top_p=float(body.get("top_p", 0.8)), top_k=20)
                    output = model.generate(**inputs, **generation)
                    token_ids = output[0, prompt_tokens:].tolist()
                content = tokenizer.decode(token_ids, skip_special_tokens=True)
                finish_reason = "length" if len(token_ids) >= max_tokens else "stop"
                response = {
                    "id": "local-" + str(time.time_ns()), "object": "chat.completion",
                    "created": int(time.time()), "model": "Qwen3-4B",
                    "choices": [{"index": 0, "message": {"role": "assistant", "content": content},
                                 "finish_reason": finish_reason}],
                    "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": len(token_ids),
                              "total_tokens": prompt_tokens + len(token_ids)},
                    "local_runtime": {"physical_gpu_index": GPU_INDEX, "enable_thinking": thinking,
                                      "physical_gpu_uuid": GPU_UUID, "effective_top_k": 20,
                                      "max_output_tokens": max_tokens,
                                      "elapsed_seconds": round(time.perf_counter() - started, 3)},
                }
                self.send_json(200, response)
                print(json.dumps({"event": "generated", "prompt_tokens": prompt_tokens, "completion_tokens": len(token_ids),
                                  "elapsed_seconds": response["local_runtime"]["elapsed_seconds"]}), flush=True)
            except (ValueError, TypeError, KeyError) as exc:
                self.send_json(400, {"error": str(exc)})
            except torch.cuda.OutOfMemoryError:
                torch.cuda.empty_cache()
                self.send_json(503, {"error": "GPU memory exhausted"})
            except (BrokenPipeError, ConnectionResetError):
                print("Client disconnected", flush=True)
            except Exception as exc:
                print("Inference error: " + repr(exc), file=sys.stderr, flush=True)
                self.send_json(500, {"error": type(exc).__name__ + ": " + str(exc)})

    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    args.state_file.parent.mkdir(parents=True, exist_ok=True)
    args.state_file.write_text(json.dumps(state, indent=2), encoding="utf-8")
    print(json.dumps({"event": "ready", **state}), flush=True)
    server.serve_forever()

if __name__ == "__main__":
    main()
