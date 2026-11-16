"""JSONL tool adapter. Test mode never exposes process or correctness feedback."""
import argparse
import json
import sys
from pathlib import Path

from .core import Session, public_event
from .catalog import LEGACY_CONTRACT, DEPENDENCY_CONTRACT
from .scoring import LEGACY_SCHEME, DEPENDENCY_SCHEME

DEFAULT_DATA = Path("data/br01_v4")
PROFILES = ("dataset", "dependency")


def environment_settings(config, profile="dataset"):
    if profile == "dependency":
        return DEPENDENCY_SCHEME, DEPENDENCY_CONTRACT
    if profile not in (None, "dataset"):
        raise ValueError("unknown environment profile: " + str(profile))
    return config.get("progress_scheme", LEGACY_SCHEME), config.get("tool_contract", LEGACY_CONTRACT)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def training_tasks(data):
    directory = Path(data) / "public/training"
    path = directory / "tasks.json"
    return read(path) if path.exists() else {"training": read(directory / "task.json")}


def load_session(data, training=False, case="Q01", profile="dataset"):
    data = Path(data)
    config = read(data / "manifest.json")
    private = read(data / "private/worlds.json")
    scheme, contract = environment_settings(config, profile)
    if training:
        tasks = training_tasks(data)
        if "training" in tasks or case == "Q01":
            case = next(iter(tasks))
        if case not in tasks:
            raise ValueError("unknown training case")
        return Session(private[case], tasks[case], config["training_budget"], training=True,
                       progress_scheme=scheme, tool_contract=contract)
    rows = [json.loads(line) for line in (data / "public/test/questions.jsonl").read_text(encoding="utf-8").splitlines()]
    selected = next((r for r in rows if r["id"] == case), None)
    if selected is None:
        raise ValueError("unknown test case")
    return Session(private[case], selected["task"], config["test_budget"],
                   progress_scheme=scheme, tool_contract=contract)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--profile", choices=PROFILES, default="dataset", help="dependency: line-based fulfilment and target-achievement scoring; dataset: retain manifest contract")
    parser.add_argument("--case", default="Q01")
    parser.add_argument("--training", action="store_true")
    parser.add_argument("--feedback", action="store_true")
    args = parser.parse_args()
    if args.feedback and not args.training:
        parser.error("test episodes cannot expose process feedback")
    session = load_session(args.data, args.training, args.case, profile=args.profile)
    print(json.dumps(session.initial(args.feedback), ensure_ascii=False), flush=True)
    for line in sys.stdin:
        try:
            call = json.loads(line)
            if not isinstance(call, dict) or not isinstance(call.get("tool"), str) or not isinstance(call.get("arguments", {}), dict):
                raise ValueError("expected tool:string and arguments:object")
        except (ValueError, TypeError):
            call = {"tool": "__invalid_request__", "arguments": {}}
        event = session.step(call["tool"], call.get("arguments", {}))
        print(json.dumps(public_event(event, args.feedback), ensure_ascii=False), flush=True)
        if session.done:
            break


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    main()
