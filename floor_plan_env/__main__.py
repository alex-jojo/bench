"""Inspect the initial actor prompt or play a floor-plan work order on stdin."""

import argparse
import json
from pathlib import Path
import sys

from .protocol import FORMATS, OFFICES, ProtocolOrder, cases_for


def emit(value):
    print(json.dumps(value, ensure_ascii=True), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("show", "play"))
    parser.add_argument("--instance", choices=OFFICES, default="FP01")
    parser.add_argument("--case", default="T01", help="Work order ID within the selected instance.")
    parser.add_argument("--format", choices=FORMATS, default="report", help="Grouped-report wire format.")
    parser.add_argument("--condition", choices=("direct", "given_rules", "skill", "experiences"), default="direct")
    parser.add_argument("--context-file", type=Path, help="English reference text for a skill or experiences condition.")
    args = parser.parse_args()
    cases = cases_for(args.instance)
    if args.case not in cases:
        parser.error(f"{args.instance} supports these work orders: {', '.join(cases)}")
    ep = ProtocolOrder(args.instance, args.case, args.format)
    if args.condition in ("skill", "experiences"):
        if args.context_file is None:
            parser.error("This condition requires --context-file.")
        context = args.context_file.read_text(encoding="utf-8")
        if not context.strip():
            parser.error("The reference text is empty.")
        messages = ep.messages(args.condition, context)
    else:
        if args.context_file is not None:
            parser.error("--context-file applies to skill or experiences conditions.")
        messages = ep.messages("rules", ep.reference()) if args.condition == "given_rules" else ep.messages()
    emit({"messages": messages})
    if args.command == "show":
        return 0
    for line in sys.stdin:
        emit(ep.step(line)["observation"])
        if ep.done:
            emit({"grade": ep.grade()})
            return 0
    print("Input ended before the order reached a terminal state.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
