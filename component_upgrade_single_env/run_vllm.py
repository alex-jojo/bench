"""Run the paired suite on a dedicated local vLLM server."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import urllib.request

from .fixtures import CASES
from .run import SETTINGS, run_episode, write


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--url", required=True)
    cli.add_argument("--out", required=True, type=Path)
    cli.add_argument("--server-pid", required=True, type=int)
    cli.add_argument("--gpu", required=True, type=int)
    cli.add_argument("--condition", choices=("direct", "given_rules"),
                     help="Run one condition. By default both conditions are evaluated.")
    args = cli.parse_args()
    with urllib.request.urlopen(args.url + "/v1/models", timeout=15) as r:
        model, = json.load(r)["data"]
    uuid = subprocess.check_output(["nvidia-smi", "-i", str(args.gpu),
                                    "--query-gpu=uuid", "--format=csv,noheader"], text=True).strip()
    proc = Path("/proc") / str(args.server_pid)
    env = (proc / "environ").read_bytes().split(b"\0")
    assert f"CUDA_VISIBLE_DEVICES={args.gpu}".encode() in env and b"CUDA_DEVICE_ORDER=PCI_BUS_ID" in env
    gpu_pids = subprocess.check_output(["nvidia-smi", "-i", uuid, "--query-compute-apps=pid",
                                        "--format=csv,noheader"], text=True).split()
    def belongs_to_server(pid):
        while pid > 1:
            if pid == args.server_pid:
                return True
            pid = int((Path("/proc") / str(pid) / "status").read_text().split("PPid:")[1].split()[0])
        return False
    assert any(belongs_to_server(int(pid)) for pid in gpu_pids)
    command = (proc / "cmdline").read_bytes().decode().strip("\0").split("\0")
    assert "vllm.entrypoints.openai.api_server" in command
    assert command[command.index("--port")+1] == args.url.rsplit(":",1)[1]
    assert model["id"] == SETTINGS["model"] and model["max_model_len"] == 32768
    args.out.mkdir(parents=True, exist_ok=False)
    jobs = [(args.url, args.out, case, condition) for index,case in enumerate(CASES)
            for condition in (("direct","given_rules") if index % 2 == 0 else ("given_rules","direct"))
            if args.condition is None or condition == args.condition]
    write(args.out / "run.json", {"settings": SETTINGS, "workers": len(jobs), "endpoint": args.url,
          "conditions": [args.condition] if args.condition else ["direct", "given_rules"],
          "health": {"runtime": "vLLM", "pid": args.server_pid, "command": command, "model": model,
                     "physical_gpu_index": args.gpu, "physical_gpu_uuid": uuid},
          "source_sha256": {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.glob("*.py")}})
    with ThreadPoolExecutor(max_workers=len(jobs)) as pool:
        rows = list(pool.map(run_episode, jobs))
    write(args.out / "results.json", rows)


if __name__ == "__main__":
    main()
