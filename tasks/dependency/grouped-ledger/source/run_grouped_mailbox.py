"""Coordinate a persistent inference mailbox while keeping the evaluator local."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
import shlex
import subprocess
import time

from .grouped import GroupedSuite
from .run_direct import save, summary, turn_batches
from .run_grouped_local import finish


class Mailbox:
    def __init__(self, host, port, remote):
        self.host, self.remote = host, remote
        opts = ["-o", "BatchMode=yes", "-o", "ConnectTimeout=10"]
        self.ssh = ["ssh", "-p", str(port), *opts, host]
        self.scp = ["scp", "-q", "-P", str(port), *opts]

    @staticmethod
    def call(argv):
        for attempt in range(40):
            try:
                r = subprocess.run(argv, capture_output=True, timeout=55, check=True)
                return r.stdout.decode().strip()
            except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as exc:
                if attempt == 39:
                    raise
                if attempt % 6 == 0:
                    print(f"Retrying a mailbox transfer after {type(exc).__name__}", flush=True)
                time.sleep(5)

    def command(self, code):
        return self.call([*self.ssh, "cd " + shlex.quote(self.remote) + " && " + code])

    def publish_request(self, request):
        name = request.name
        digest = sha256(request.read_bytes()).hexdigest()
        code = f'if test -f {name}; then sha256sum {name}; else echo new; fi'
        existing = self.command(code)
        if existing == "new":
            self.call([*self.scp, str(request), f"{self.host}:{self.remote}/{name}.staging"])
            existing = self.command(f"mv {name}.staging {name} && sha256sum {name}")
        if existing.split()[0] != digest:
            raise RuntimeError(f"Different actor request already in mailbox for {name}")

    def fetch(self, path):
        if path.is_file():
            return
        name = path.name
        while True:
            status = self.command(f"if test -f {name}; then echo ready; "
                                  "elif kill -0 \"$(cat worker.pid)\" 2>/dev/null; then echo pending; else echo stopped; fi")
            if status == "ready":
                break
            if status != "pending":
                raise RuntimeError(f"Inference worker stopped before producing {name}")
            time.sleep(15)
        tmp = path.with_suffix(".download")
        self.call([*self.scp, f"{self.host}:{self.remote}/{name}", str(tmp)])
        json.loads(tmp.read_bytes())
        tmp.replace(path)


def run(args):
    suite = GroupedSuite()
    questions = suite.questions(args.instance)
    eps = {q["id"]: suite.session(args.instance, q) for q in questions}
    ref = ("rules", suite.reference(args.instance, "workshop")) if args.condition == "given_rules" else ()
    histories = {case: ep.messages(*ref) for case, ep in eps.items()}
    transport = args.out / "transport"
    transport.mkdir(parents=True, exist_ok=True)
    box = Mailbox(args.host, args.port, args.remote)
    box.fetch(transport / "header.json")
    manifest = json.loads((transport / "header.json").read_bytes())
    files = [*suite.artifacts(), *[Path(__file__).with_name(n) for n in (
             "model_worker.py", "run_grouped_local.py", "run_grouped_mailbox.py")]]
    manifest.update(condition=args.condition, instance=args.instance, order_set=suite.order_set(args.instance),
                    batch_size=12, fixture_hashes={
                        str(f.relative_to(Path(__file__).parent)): sha256(f.read_bytes()).hexdigest() for f in files})
    save(args.out / "manifest.json", manifest)
    if ref:
        save(args.out / "rules.json", {"kind": ref[0], "content": ref[1]})
    save(args.out / "progress.json", summary(eps))
    for n, pending in turn_batches(eps, 12):
        for case in pending:
            save(args.out / case / f"request-{n:02}.json", histories[case])
        request = transport / f"request-{n:02}.json"
        messages = [histories[c] for c in pending]
        request.write_bytes(json.dumps(messages, ensure_ascii=True, separators=(",", ":")).encode("ascii"))
        response = transport / f"response-{n:02}.json"
        if not response.exists():
            box.publish_request(request)
            box.fetch(response)
        records = json.loads(response.read_bytes())["records"]
        if len(records) != len(pending):
            raise RuntimeError("Response batch size mismatch")
        for case, rec in zip(pending, records):
            ep = eps[case]
            step = ep.step(rec["final"], usable=rec["usable"])
            save(args.out / case / f"step-{n:02}.json", {**rec, "transition": step})
            histories[case].extend([{"role": "assistant", "content": rec["final"]},
                {"role": "user", "content": ep.observation_message(step["observation"])}])
        save(args.out / "progress.json", summary(eps))
        print(f"Round {n}: {len(records)} model actions", flush=True)
    box.command("touch STOP")
    finish(args.out, suite, args.instance, questions, eps, ref)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--instance", default="R01")
    parser.add_argument("--condition", required=True, choices=("direct", "given_rules"))
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--remote", required=True)
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", required=True, type=int)
    run(parser.parse_args())
