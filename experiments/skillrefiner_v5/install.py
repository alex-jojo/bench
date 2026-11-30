"""Apply the SkillRefiner v5 code changes to a freshly staged run, or verify them."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def fingerprint(data):
    return hashlib.sha256(data.replace(b"\r\n", b"\n").rstrip(b"\n") + b"\n").hexdigest()


def prepare(root, family, check=False):
    root = root.resolve(strict=True)
    release = json.loads(Path(__file__).with_name("updates.json").read_bytes())
    profile = release["families"][family]
    entries = [(root / profile["source"], item) for item in release["shared"]]
    entries.extend((root, item) for item in profile["launchers"])
    if not check and family != "repository":
        markers = ("RUN.json", "plan.json", "run-plan.json", "dispatch.pid", "runner.pid", "dispatch.lock")
        results = root / "results"
        if any((root / name).exists() for name in markers) or (results.is_dir() and any(results.iterdir())):
            raise ValueError(f"Stage a fresh run directory before installing: {root}")
    changes = {}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        subprocess.run(["git", "init", "--quiet", str(work)], check=True)
        for base, entry in entries:
            path = Path(entry["path"])
            if (base / "pyproject.toml").is_file():
                packages = {"skill_experiments": "experiments/skill_experiments",
                            "order_checkout_env": "tasks/boolean/checkout-promotions/source"}
                if path.parts[0] in packages:
                    path = Path(packages[path.parts[0]], *path.parts[1:])
            target = base / path
            if target.resolve() != target or not target.is_relative_to(root):
                raise ValueError(f"Expected a private copy of the staged file: {target}")
            if not target.is_file() and entry.get("optional"):
                continue
            original = target.read_bytes()
            if fingerprint(original) in entry["v5"]:
                continue
            staged = work / entry["path"]
            staged.parent.mkdir(parents=True, exist_ok=True)
            source = original.replace(b"\r\n", b"\n")
            if entry["path"] in ("worker.py", "dispatch.py"):
                # The standalone launcher snapshots vary in their trailing blank lines.
                source = source.rstrip(b"\n") + b"\n"
            staged.write_bytes(source)
            git = ["git", "-C", str(work), "apply", "--whitespace=nowarn"]
            diff = entry["patch"].encode()
            reverse = subprocess.run([*git, "--reverse", "--check", "-"], input=diff, capture_output=True)
            if reverse.returncode == 0:
                continue
            if check:
                raise ValueError(f"SkillRefiner v5 is not installed in {target}")
            result = subprocess.run([*git, "-"], input=diff, capture_output=True)
            if result.returncode and "upgrade_patch" in entry:
                # A fresh directory can contain a worker already prepared by the previous v5 release.
                result = subprocess.run([*git, "-"], input=entry["upgrade_patch"].encode(), capture_output=True)
                if result.returncode == 0:
                    result = subprocess.run([*git, "--reverse", "--check", "-"], input=diff, capture_output=True)
            if result.returncode:
                raise ValueError(f"Incompatible source in {target}: {result.stderr.decode(errors='replace')}")
            updated = staged.read_bytes()
            compile(updated, str(target), "exec")
            changes[target] = (original, updated)
        if not check:
            for target, (original, updated) in changes.items():
                if target.read_bytes() != original:
                    raise ValueError(f"Source changed during staging: {target}")
                with tempfile.NamedTemporaryFile(dir=target.parent, delete=False) as stream:
                    pending = Path(stream.name)
                    stream.write(updated)
                try:
                    shutil.copymode(target, pending)
                    os.replace(pending, target)
                finally:
                    pending.unlink(missing_ok=True)
    return {"family": family, "skillrefiner_protocol": release["protocol"], "files_updated": len(changes)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family", choices=("boolean", "state", "multiselect", "dependency", "repository"))
    parser.add_argument("root", type=Path, help="Prepared run directory, or the benchmark checkout for repository mode")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify the installation without writing changes")
    mode.add_argument("--dispatch", action="store_true", help="Install v5 and start the staged family's dispatcher")
    args = parser.parse_args()
    if args.dispatch and args.family == "repository":
        parser.error("Select the family of the staged dispatcher")
    root = args.root.resolve(strict=True)
    print(json.dumps(prepare(root, args.family, check=args.check)), flush=True)
    if args.dispatch:
        os.chdir(root)
        if (root / "refiner-runtime.json").is_file():
            os.environ.setdefault("BENCH_SKILLREFINER_RUNTIME", str(root / "refiner-runtime.json"))
        os.execv(sys.executable, [sys.executable, "-Bu", str(root / "dispatch.py")])
