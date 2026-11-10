"""Observe an explicitly configured local service; never start or restart it."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time
import urllib.request

from skill_experiments.model import save
from .runner import require, sha


def snapshot(config, phase, pin=None):
    endpoint, settings = config["endpoints"][phase], config["settings"]
    url = endpoint["base_url"].rstrip("/").removesuffix("/v1") + "/health"
    with urllib.request.urlopen(url, timeout=10) as response:
        health = json.load(response)
    cap = settings["test_tokens"] if phase == "test" else max(
        [settings["extraction_tokens"] if c == "qwen_one" else settings["individual_tokens"]
         for c in config["conditions"] if c.startswith("qwen_")])
    require(health["status"] == "ready" and health["physical_gpu_index"] == endpoint["gpu_index"]
            and health.get("physical_gpu_uuid", health.get("cuda_visible_devices")) == endpoint["gpu_uuid"]
            and Path(health["model_path"]).resolve() == Path(config["model_path"])
            and health["dtype"] == "torch.bfloat16" and health["max_model_len"] == settings["context_window"]
            and health["max_output_tokens"] >= cap and health["effective_top_k"] == settings["top_k"],
            "Existing service model/GPU/settings do not match configuration")
    proc = Path("/proc") / str(health["pid"])
    require(proc.stat().st_uid == os.getuid(), "Service is not owned by the current user")
    source = Path(endpoint["service_source"])
    identity = {"pid": health["pid"], "owner_uid": proc.stat().st_uid,
                "start_ticks": (proc / "stat").read_text().rsplit(")", 1)[1].split()[19],
                "argv": (proc / "cmdline").read_bytes().decode().split("\0")[:-1],
                "cwd": str((proc / "cwd").resolve()), "source_file": str(source), "source_sha256": sha(source)}
    require(pin is None or identity == pin, "Service process or source changed since preflight")
    lines = subprocess.check_output(["nvidia-smi", "--query-compute-apps=gpu_uuid,pid",
                                     "--format=csv,noheader,nounits"], text=True).splitlines()
    pids = [int(line.split(",")[1]) for line in lines if line.split(",")[0].strip() == endpoint["gpu_uuid"]]
    require(identity["pid"] in pids, "Service is not resident on the configured GPU")
    foreign = sorted(p for p in pids if p != identity["pid"])
    policy = config["resource_policy"]
    require(policy["allow_foreign_processes"] or not foreign, "GPU contains another process")
    memory = subprocess.check_output(["nvidia-smi", "--id=" + str(endpoint["gpu_index"]),
        "--query-gpu=uuid,memory.free,utilization.gpu", "--format=csv,noheader,nounits"], text=True).strip().split(",")
    require(memory[0].strip() == endpoint["gpu_uuid"], "GPU UUID changed")
    floor = policy["minimum_free_with_foreign_mib"] if foreign else policy["sole_service_cache_floor_mib"]
    return {"identity": identity, "health": health, "foreign_pids": foreign, "free_mib": int(memory[1]),
            "required_free_mib": floor, "memory_ready": int(memory[1]) >= floor, "utilization": int(memory[2])}


class GuardedTransport:
    def __init__(self, delegate, config, pins, out, verify_inputs):
        self.delegate, self.config, self.pins = delegate, config, pins
        self.out, self.verify_inputs = Path(out), verify_inputs
        self.count, self.last_finished = 0, None

    def __call__(self, payload, metadata):
        policy = self.config["resource_policy"]
        if self.last_finished is not None:
            delay = policy["post_response_yield_seconds"] - (time.monotonic() - self.last_finished)
            if delay > 0:
                time.sleep(delay)
        deadline = time.monotonic() + policy["max_resource_wait_seconds"]
        while True:
            self.verify_inputs()
            snap = snapshot(self.config, metadata["endpoint"], self.pins[metadata["endpoint"]])
            require(snap["health"]["max_output_tokens"] >= payload["max_tokens"], "Service output cap changed")
            if snap["memory_ready"]:
                break
            save(self.out / "RESOURCE_STATUS.json", {"state": "waiting_for_memory", "metadata": metadata, **snap})
            require(time.monotonic() < deadline, "Resource wait expired; no model request was sent")
            time.sleep(policy["wait_seconds"])
        self.count += 1
        receipt = {"dispatch_number": self.count, "metadata": metadata, "snapshot": snap,
                   "request_sha256": hashlib.sha256(json.dumps(payload, ensure_ascii=False).encode()).hexdigest(),
                   "no_retry": True, "at_unix": time.time()}
        save(self.out / "dispatches" / f"{self.count:06}.json", receipt)
        save(self.out / "RESOURCE_STATUS.json", {"state": "dispatched", **receipt})
        raw = self.delegate(payload, metadata)
        self.last_finished = time.monotonic()
        return raw
