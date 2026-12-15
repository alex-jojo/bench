"""Render model messages, export recorded experience or grade one final response."""
import argparse
import json
from pathlib import Path
import sys

from . import DEFAULT_PROTOCOL, INSTANCES, histories, messages, score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("messages")
    show.add_argument("--protocol", choices=("selection", "interactive"), default=DEFAULT_PROTOCOL,
                      help="Render the opening of a tool episode (default) or the single-response prompt")
    grade = commands.add_parser("score")
    history = commands.add_parser("histories")
    for sub in (show, grade, history):
        sub.add_argument("instance", choices=INSTANCES)
    for sub in (show, grade):
        sub.add_argument("case", choices=[f"Q{i:02d}" for i in range(1, 13)])
    show.add_argument("--condition", choices=("direct", "given_rules", "direct20", "skill"), default="direct")
    show.add_argument("--skill-file", type=Path)
    grade.add_argument("--response", help="The model's final JSON response. Defaults to standard input.")
    args = parser.parse_args()
    if args.command == "histories":
        for row in histories(args.instance):
            print(json.dumps(row, ensure_ascii=False))
        return
    if args.command == "messages":
        skill = args.skill_file.read_text(encoding="utf-8") if args.skill_file else None
        try:
            if args.protocol == "interactive":
                from .interactive import opening
                result = opening(args.instance, args.case, args.condition, skill, expanded_letter=True)
            else:
                result = messages(args.instance, args.case, args.condition, skill=skill)
        except ValueError as exc:
            parser.error(str(exc))
    else:
        response = sys.stdin.read() if args.response is None else args.response
        result = score(args.instance, args.case, response)
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
