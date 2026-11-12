"""Read-only progress display; does not launch or resume model calls."""
import argparse
import json
import os
import time
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    args = p.parse_args()
    while True:
        progress = args.out / "progress.json"
        if progress.exists():
            data = json.loads(progress.read_text(encoding="utf-8"))
            completed = data.get("completed", 0)
            total = data["planned"]
            bar = "#" * completed + "." * (total - completed)
            print("\033[2J\033[H", end="")
            print(f"P01 next-state test{total} | Qwen3-4B thinking | GPU1")
            manifest = json.loads((args.out / "manifest.json").read_text(encoding="utf-8"))
            context = "One-shot induced skill" if manifest["condition"] == "one_shot_induced_skill_only" else "Given rules" if manifest["given_rules_provided"] else "No rules"
            print(f"{context} | one call per question")
            print(f"[{bar}] {completed}/{total}  status={data['status']}  elapsed={data.get('elapsed_seconds',0)}s")
            print("Current:", data.get("current_case", "-"), "calls:", data.get("actual_model_calls", 0))
            if "correct" in data:
                print("Final correct:", data["correct"], "/", total)
            if data["status"] == "complete":
                print("Finished. Results:", args.out)
                return
        fatal = args.out / "FATAL.json"
        if fatal.exists():
            print("FATAL: inspect preserved files; do not relaunch.")
            print(fatal.read_text(encoding="utf-8"))
            return
        time.sleep(1)


if __name__ == "__main__":
    main()
