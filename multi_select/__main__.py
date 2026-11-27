"""Render model messages, export recorded experience or grade one final response."""
import argparse
import json
from pathlib import Path
import sys

from . import INSTANCES, histories, messages, score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    show = commands.add_parser("messages")
    show.add_argument("--protocol", choices=("selection", "interactive"), default="selection",
                      help="Render the single-response prompt or the opening of a tool episode")
    grade = commands.add_parser("score")
    history = commands.add_parser("histories")
    interact = commands.add_parser("interactive", help="Run native tool episodes and export held-out trajectories")
    for sub in (show, grade, history, interact):
        sub.add_argument("instance", choices=INSTANCES)
    for sub in (show, grade):
        sub.add_argument("case", choices=[f"Q{i:02d}" for i in range(1, 13)])
    interact.add_argument("case", nargs="?", choices=[f"Q{i:02d}" for i in range(1, 13)],
                          help="Run one case. Omit to run all twelve for this instance.")
    interact.add_argument("--out", type=Path, required=True, help="New run directory")
    interact.add_argument("--port", type=int, help="Local Qwen3 vLLM endpoint port")
    interact.add_argument("--feedback", choices=("hidden", "step"), default="hidden",
                          help="Show the model only the tool result (hidden) or also the current action's reward (step)")
    for sub in (show, interact):
        sub.add_argument("--condition", choices=["direct", "given_rules", "direct20", "skill"], default="direct")
        sub.add_argument("--skill-file", type=Path)
    grade.add_argument("--response", help="The model's final JSON response. Defaults to standard input.")
    args = parser.parse_args()
    if args.command == "interactive":
        from .interactive import run
        if (args.condition == "skill") != (args.skill_file is not None):
            parser.error("Use --condition skill together with --skill-file.")
        try:
            run(args)
        except (ValueError, FileExistsError) as error:
            parser.error(str(error))
        return
    if args.command == "histories":
        for row in histories(args.instance):
            print(json.dumps(row, ensure_ascii=False))
        return
    if args.command == "messages":
        skill = args.skill_file.read_text(encoding="utf-8") if args.skill_file else None
        try:
            if args.protocol == "interactive":
                from .interactive import opening
                result = opening(args.instance, args.case, args.condition, skill)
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
