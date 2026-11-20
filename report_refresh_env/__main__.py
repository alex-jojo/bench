"""Public prompt inspection, interactive execution and author verification."""

import argparse
import json
import sys

from .adapter import RULE_FORMATS, get_suite


def emit(value):
    print(json.dumps(value, ensure_ascii=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    verify_parser = sub.add_parser("verify", help="Audit the frozen fixtures and replay optimal traces.")
    verify_parser.add_argument("--mode", choices=("build", "refresh", "grouped"), default="build")
    for name in ("list", "show", "play"):
        entry = sub.add_parser(name)
        entry.add_argument("--mode", choices=("build", "refresh", "grouped"), default="build")
        entry.add_argument("--instance", default="R01")
        if name != "list":
            entry.add_argument("--case", required=True, help="Test order, e.g. T01.")
            entry.add_argument("--condition", choices=("direct", "given_rules"), default="direct")
            entry.add_argument("--rules-format", choices=RULE_FORMATS, default="workshop")
    args = parser.parse_args()
    if args.command == "verify":
        if args.mode == "grouped":
            from .grouped import verify
        elif args.mode == "build":
            from .build import verify
        else:
            from .fixtures import verify
        emit(verify())
        return 0
    suite = get_suite(args.mode)
    if args.instance not in suite.instances():
        parser.error("Unknown released instance")
    questions = suite.questions(args.instance)
    if args.command == "list":
        emit([{"id": q["id"], "target": q["initial"]["target"]} for q in questions])
        return 0
    question = next((q for q in questions if q["id"] == args.case), None)
    if question is None:
        parser.error("Unknown case ID")
    episode = suite.session(args.instance, question)
    prompt_args = ()
    if args.condition == "given_rules":
        try:
            prompt_args = ("rules", suite.reference(args.instance, args.rules_format))
        except ValueError as exc:
            parser.error(str(exc))
    emit({"messages": episode.messages(*prompt_args, rules_format=args.rules_format)})
    if args.command == "show":
        return 0
    for line in sys.stdin:
        result = episode.step(line)
        emit(result["observation"])
        if episode.done:
            emit({"grade": episode.grade()})
            return 0
    print("Input ended before the order reached a terminal state.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
