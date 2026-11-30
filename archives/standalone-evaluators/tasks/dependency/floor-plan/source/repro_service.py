"""Start and fingerprint the Linux vLLM service used by the complete-stock replay."""
from contextlib import contextmanager
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import ProxyHandler, build_opener


# All benchmark traffic stays on loopback, including on hosts with a default HTTP proxy.
LOCAL_HTTP = build_opener(ProxyHandler({}))


def nvidia(gpu, query):
    return subprocess.check_output(["nvidia-smi", "-i", gpu, query, "--format=csv,noheader"], text=True).strip()


def service_args(profile, model, port):
    flags = profile["historical_service"]
    cmd = ["-B", "-m", "vllm.entrypoints.openai.api_server", "--host", "127.0.0.1",
           "--port", str(port), "--model", str(model), "--served-model-name", profile["request_settings"]["model"]]
    for flag in ("dtype", "max_model_len", "max_num_seqs", "gpu_memory_utilization", "max_num_batched_tokens"):
        cmd.extend(["--" + flag.replace("_", "-"), str(flags[flag])])
    for flag in ("enable_prefix_caching", "enforce_eager"):
        if flags[flag]:
            cmd.append("--" + flag.replace("_", "-"))
    if flags["reasoning_parser"]:
        cmd.extend(["--reasoning-parser", flags["reasoning_parser"]])
    return cmd + ["--disable-log-requests", "--seed", str(flags["seed"])]


def get_json(endpoint, path):
    with LOCAL_HTTP.open(endpoint + path, timeout=15) as response:
        return json.load(response)


def file_hash(path):
    digest = sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(4 * 1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


@contextmanager
def historical_service(args, profile, source, out):
    import torch

    gpu = nvidia(args.gpu, "--query-gpu=uuid")
    packages = {k: version(k) for k in source["packages"]}
    if packages != source["packages"] or torch.__version__ != source["torch_build"]:
        raise RuntimeError(f"Runtime differs from the historical package versions: {packages}, {torch.__version__}")
    required_env = dict(source["service_environment"],
                        VLLM_USE_FLASHINFER_SAMPLER=profile["historical_service"]["VLLM_USE_FLASHINFER_SAMPLER"])
    model = args.model or Path(os.environ.get("FLOOR_PLAN_MODEL", source["historical_model_directory"]))
    port = args.port
    proc = None
    if args.attach_pid is not None:
        pid = args.attach_pid
        root = Path(f"/proc/{pid}")
        words = [os.fsdecode(w) for w in (root / "cmdline").read_bytes().split(b"\0") if w]
        if root.stat().st_uid != os.getuid() or not os.path.samefile(root / "exe", sys.executable):
            raise ValueError("Attach with the service's Python interpreter and owner")
        if "--port" not in words or "--model" not in words:
            raise ValueError("Expected the local vLLM API server PID")
        if args.model is None and "FLOOR_PLAN_MODEL" not in os.environ:
            model = Path(words[words.index("--model") + 1])
        port = int(words[words.index("--port") + 1]) if port is None else port
        if words[1:] != service_args(profile, model, port):
            raise ValueError("Existing service arguments differ from the historical recipe")
        env = dict(os.fsdecode(v).split("=", 1) for v in (root / "environ").read_bytes().split(b"\0") if v)
        if any(env.get(k) != value for k, value in required_env.items()):
            raise ValueError("Existing service environment differs from the historical recipe")
    else:
        if nvidia(args.gpu, "--query-compute-apps=pid"):
            raise RuntimeError(f"GPU {gpu} is occupied. Choose a free GPU or attach to a matching service.")
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", port or 0))
            port = probe.getsockname()[1]
        env = {k: v for k, v in os.environ.items() if not k.startswith("VLLM_")}
        env.update(required_env)
        env["CUDA_VISIBLE_DEVICES"] = gpu

    model = model.resolve(strict=True)
    model_hashes = {name: file_hash(model / name) for name in source["model_files_sha256"]}
    if model_hashes != source["model_files_sha256"]:
        raise ValueError("Model weights, tokenizer or generation configuration differ from the historical files")
    endpoint = f"http://127.0.0.1:{port}"
    if args.attach_pid is None:
        words = [sys.executable, *service_args(profile, model, port)]
        with (out / "vllm.log").open("xb") as log:
            proc = subprocess.Popen(words, env=env, stdin=subprocess.DEVNULL, stdout=log,
                                    stderr=subprocess.STDOUT, start_new_session=True)
        pid = proc.pid
    try:
        deadline = time.monotonic() + 900
        while True:
            if proc and proc.poll() is not None:
                raise RuntimeError(f"vLLM exited during startup. See {out / 'vllm.log'}")
            try:
                models = get_json(endpoint, "/v1/models")["data"]
                break
            except (URLError, TimeoutError):
                if not proc or time.monotonic() >= deadline:
                    raise
                time.sleep(1)
        engine_pids = nvidia(args.gpu, "--query-compute-apps=pid").splitlines()
        children = (Path(f"/proc/{pid}/task/{pid}/children").read_text()).split()
        if not set(children).intersection(engine_pids):
            raise ValueError("The selected GPU does not host this API server's engine")
        api_version = get_json(endpoint, "/version")["version"]
        if (api_version != packages["vllm"] or len(models) != 1 or
                models[0]["id"] != profile["request_settings"]["model"] or
                models[0]["max_model_len"] != profile["historical_service"]["max_model_len"] or
                Path(models[0]["root"]).resolve() != model):
            raise ValueError("The live endpoint does not match the expected model, version and context limit")
        yield dict(endpoint=endpoint, pid=pid, attached=proc is None, argv=words,
                   environment={k: env[k] for k in [*required_env, "CUDA_VISIBLE_DEVICES"]},
                   gpu=nvidia(args.gpu, "--query-gpu=index,uuid,name,driver_version"),
                   python=sys.version, packages=packages, cuda=torch.version.cuda, torch_build=torch.__version__,
                   model_revision=source["model_revision"], model_files_sha256=model_hashes, vllm_version=api_version)
    finally:
        if proc and proc.poll() is None:
            os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=90)
            except subprocess.TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
