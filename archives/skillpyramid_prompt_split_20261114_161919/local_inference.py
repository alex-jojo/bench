"""Single-device Transformers inference for the native offline SkillPyramid."""
import gc
from offline_skill_pyramid.english_inputs import english_messages
import json
import os
import subprocess
import threading
import time
from pathlib import Path

import torch
from accelerate import dispatch_model
from transformers import AutoModelForCausalLM, AutoTokenizer


MIB = 1024 ** 2


class LocalContextLimit(ValueError):
    """The actual prompt plus its reserved completion exceeds the context window."""


class LocalIncompleteSkill(ValueError):
    """The model ended a build/creation call without a complete skill response."""


def write_json(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)


class LocalModel:
    model_name = "Qwen3-4B"
    context_window = 32768
    sampling = {"temperature": 0.6, "top_p": 0.95, "top_k": 20}

    def __init__(self, model_path, run_dir, gpu_index, gpu_uuid):
        self.path = Path(model_path).resolve(strict=True)
        self.root = Path(run_dir)
        self.calls = self.root / "model_calls"
        self.calls.mkdir(parents=True, exist_ok=True)
        self.serial = max((int(p.name) for p in self.calls.iterdir() if p.name.isdecimal()), default=0)
        self.lock = threading.Lock()
        self.local = threading.local()
        self.last_error = None
        self.gpu_index = int(gpu_index)
        self.gpu_uuid = str(gpu_uuid)
        uuid = subprocess.check_output(
            ["nvidia-smi", "-i", str(gpu_index), "--query-gpu=uuid", "--format=csv,noheader"],
            text=True,
        ).strip()
        if uuid != self.gpu_uuid or os.environ.get("CUDA_VISIBLE_DEVICES") not in (str(gpu_index), uuid):
            raise RuntimeError("Physical GPU or CUDA_VISIBLE_DEVICES disagrees with the requested device")
        if torch.cuda.device_count() != 1:
            raise RuntimeError("Exactly one CUDA device must be visible")
        device = torch.cuda.get_device_properties(0)
        if str(device.uuid).removeprefix("GPU-") != uuid.removeprefix("GPU-"):
            raise RuntimeError(f"Logical cuda:0 is {device.uuid}, expected {uuid}")
        self.tokenizer = AutoTokenizer.from_pretrained(self.path, local_files_only=True)
        self.model = None
        self.guard = 1536 * MIB
        self.offload_cache = False
        self.eos = set()
        self._configure()

    def _runtime(self, status, **fields):
        write_json(self.root / f"model_runtime_{os.getpid()}.json", {
            "status": status, "time": time.time(), "pid": os.getpid(),
            "gpu_index": self.gpu_index, "gpu_uuid": self.gpu_uuid, "model_path": str(self.path),
            "backend": "in-process Transformers + Accelerate dispatch_model",
            "dtype": "bfloat16", "enable_thinking": True, "sampling": self.sampling,
            "build_create_max_tokens": 16384, "answer_max_tokens": 4096,
            "context_window": self.context_window, **fields,
        })

    def _release(self):
        self.model = None
        gc.collect()
        torch.cuda.empty_cache()

    def _configure(self):
        self._release()
        while True:
            free = torch.cuda.mem_get_info(0)[0]
            if free < 1500 * MIB:
                self._runtime("waiting_for_memory", free_mib=free // MIB)
                time.sleep(30)
                continue
            try:
                self._load(free)
                return
            except torch.OutOfMemoryError:
                # Drop the traceback and its model references before reallocating.
                pass
            self.guard += 512 * MIB
            self._release()
            self._runtime("retrying_placement", free_mib=free // MIB, reserve_mib=self.guard // MIB)
            time.sleep(5)

    def _load(self, free):
        model = AutoModelForCausalLM.from_pretrained(
            self.path, local_files_only=True, torch_dtype=torch.bfloat16,
            low_cpu_mem_usage=True, attn_implementation="sdpa",
        ).eval()
        if model.config.model_type != "qwen3" or not model.config.tie_word_embeddings:
            raise ValueError("Expected Qwen3 with tied input and output embeddings")

        def size(module):
            return sum(p.numel() * p.element_size() for p in module.parameters())

        # The tied vocabulary matrix is used for every token. Keep both of its
        # modules on one device. CPU-backed modules are executed on cuda:0 by
        # Accelerate and their weights are released immediately after the forward.
        available = free - self.guard
        vocab_size = size(model.model.embed_tokens)
        vocab_device = 0 if available >= vocab_size else "cpu"
        placement = {"model.embed_tokens": vocab_device, "lm_head": vocab_device,
                     "model.norm": 0, "model.rotary_emb": 0}
        if vocab_device == 0:
            available -= vocab_size
        resident = 0
        for index, layer in enumerate(model.model.layers):
            layer_size = size(layer)
            where = 0 if available >= layer_size else "cpu"
            placement[f"model.layers.{index}"] = where
            if where == 0:
                available -= layer_size
                resident += 1
        self.model = dispatch_model(model, device_map=placement, main_device=0,
                                    skip_keys=["past_key_values", "past_key_value"])
        self.cpu_backed_weights = resident == 0 and vocab_device == "cpu"
        eos = self.model.generation_config.eos_token_id
        self.eos = {eos} if isinstance(eos, int) else set(eos)
        self._runtime("ready", resident_layers=resident, total_layers=len(model.model.layers),
                      free_before_mib=free // MIB, free_after_mib=torch.cuda.mem_get_info(0)[0] // MIB,
                      reserve_mib=self.guard // MIB, device_map=placement,
                      kv_cache="offloaded" if self.offload_cache else "dynamic")

    @property
    def last_answer_usable(self):
        return getattr(self.local, "answer_usable", False)

    def raise_if_failed(self):
        if self.last_error:
            raise RuntimeError(self.last_error)

    def generate(self, prompt, system_prompt=None):
        messages = [{"role": "system", "content": system_prompt}] if system_prompt else []
        return self.generate_messages([*messages, {"role": "user", "content": prompt}])

    def generate_messages(self, messages):
        result = self.generate_raw(messages, 16384)
        if not result["thinking_closed"] or not result["final"].strip() or result["finish_reason"] != "stop":
            raise LocalIncompleteSkill(
                f"{result['call_dir']}: incomplete build/creation response "
                f"(finish_reason={result['finish_reason']}, thinking_closed={result['thinking_closed']}, "
                f"nonempty_final={bool(result['final'].strip())})"
            )
        return result["final"]

    def answer(self, messages):
        result = self.generate_raw(messages, 4096)
        self.local.answer_usable = result["thinking_closed"]
        return result["final"]

    def _sample(self, input_ids, budget):
        batch = torch.tensor([input_ids], device="cuda:0")
        cache_args = {"cache_implementation": "offloaded"} if self.offload_cache else {}
        with torch.inference_mode():
            out = self.model.generate(
                input_ids=batch, attention_mask=torch.ones_like(batch),
                do_sample=True, max_new_tokens=budget, use_cache=True, logits_to_keep=1,
                **cache_args, **self.sampling,
            )
        return out[0, len(input_ids):].cpu().tolist()

    def prepare_messages(self, messages, *, authoring):
        from skill_experiments.public_rules import with_public_rules
        rules = self.authoring_rules if authoring else self.public_rules
        return with_public_rules(english_messages(messages, authoring=authoring), rules)

    def generate_raw(self, messages, budget):
        """Return the raw response and native thinking split for recorded transports."""
        messages = self.prepare_messages(messages, authoring=budget == 16384)
        if budget not in (16384, 4096):
            raise ValueError(f"Unexpected generation budget: {budget}")
        with self.lock:
            self.raise_if_failed()
            self.serial += 1
            folder = self.calls / f"{self.serial:06d}"
            folder.mkdir()
            ids = self.tokenizer.apply_chat_template(messages, tokenize=True, add_generation_prompt=True,
                                                     enable_thinking=True)
            write_json(folder / "request.json", {"messages": messages, "input_tokens": len(ids),
                       "max_tokens": budget, "sampling": self.sampling, "enable_thinking": True,
                       "gpu_uuid": self.gpu_uuid})
            if len(ids) + budget > self.context_window:
                raise LocalContextLimit(f"{folder}: {len(ids)} input + {budget} output exceeds {self.context_window}")
            started = time.time()
            rng = torch.cuda.get_rng_state(0)
            retry = 0
            try:
                while True:
                    try:
                        token_ids = self._sample(ids, budget)
                        break
                    except torch.OutOfMemoryError:
                        pass
                    retry += 1
                    write_json(folder / f"memory_retry_{retry:02d}.json", {
                        "time": time.time(), "free_mib": torch.cuda.mem_get_info(0)[0] // MIB,
                        "previous_reserve_mib": self.guard // MIB,
                    })
                    if self.offload_cache and self.cpu_backed_weights:
                        # No more weights can be moved off-device. Release our
                        # allocations and give colocated jobs time to progress.
                        self._release()
                        self._runtime("waiting_for_memory", retry=retry, call=str(folder))
                        time.sleep(60)
                    self.offload_cache = True
                    self.guard += 512 * MIB
                    self._configure()
                    torch.cuda.set_rng_state(rng, 0)
            except Exception as exc:
                self.last_error = f"{type(exc).__name__} at {folder}: {exc}"
                write_json(folder / "failure.json", {"error": self.last_error})
                raise
            text = self.tokenizer.decode(token_ids, skip_special_tokens=True)
            closed = text.count("</think>") == 1
            reasoning, final = text.split("</think>", 1) if closed else (text, "")
            result = {"content": text, "token_ids": token_ids, "prompt_tokens": len(ids),
                      "completion_tokens": len(token_ids), "thinking_closed": closed, "final": final,
                      "finish_reason": "stop" if token_ids and token_ids[-1] in self.eos else "length",
                      "call_dir": str(folder), "started": started, "finished": time.time()}
            write_json(folder / "raw_response.json", result)
            (folder / "native_reasoning.txt").write_text(reasoning.removeprefix("<think>").strip(), encoding="utf-8")
            (folder / "final.txt").write_text(final, encoding="utf-8")
            return result
