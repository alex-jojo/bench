"""Inspect prompts and interact with one independent gift-box episode."""
import argparse
import json
from pathlib import Path
import sys

from .core import Box
from .dataset import DEFAULT_DATA, execution_messages, induction_messages, question


def emit(value):
    print(json.dumps(value, indent=2), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    location = parser.add_mutually_exclusive_group()
    location.add_argument("--data", type=Path)
    location.add_argument("--instance", choices=[f"GB{i:02}" for i in range(1, 13)])
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("show", "messages", "play"):
        subparser = sub.add_parser(name)
        subparser.add_argument("case")
        if name in {"messages", "play"}:
            subparser.add_argument("--condition", choices=("direct", "direct20", "given_rules", "skill"),
                                   default="direct")
            subparser.add_argument("--skill-file", type=Path)
    sub.add_parser("induce").add_argument("--trace")
    sub.add_parser("verify")
    sub.add_parser("instances")
    sub.add_parser("verify-suite")
    args = parser.parse_args()
    if args.command in {"instances", "verify-suite"}:
        if args.instance:
            parser.error("Use --instance with commands for one store.")
        root = args.data or DEFAULT_DATA.parent
        if args.command == "instances":
            emit(sorted(p.name for p in root.glob("GB[0-9][0-9]") if (p / "public/test/questions.jsonl").is_file()))
        else:
            from .verify import verify_suite
            emit(verify_suite(root))
        return
    args.data = args.data or DEFAULT_DATA.parent / (args.instance or "GB01")
    if args.command == "verify":
        from .verify import verify
        emit(verify(args.data))
    elif args.command == "show":
        emit(question(args.data, args.case))
    elif args.command == "induce":
        emit(induction_messages(args.data, args.trace))
    else:
        if (args.condition == "skill") != (args.skill_file is not None):
            parser.error("Supply --skill-file exactly when using --condition skill.")
        skill = args.skill_file.read_text(encoding="utf-8") if args.skill_file else None
        messages = execution_messages(args.data, args.case, args.condition, skill)
        emit(messages)
        if args.command == "play":
            session = Box()
            for line in sys.stdin:
                emit(session.step(line))
                if session.status != "open":
                    break


if __name__ == "__main__":
    main()
