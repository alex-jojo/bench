"""Preview, play and verify the meeting-room benchmark offline."""
import argparse
import json
from pathlib import Path
import sys

from .core import INSTANCES, Room, grade
from .prompts import histories, opening
from .selection import required_ids, score


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--instance", choices=INSTANCES, default="MR01")
    commands = cli.add_subparsers(dest="command", required=True)
    for name in ("instances", "histories", "verify", "verify-suite"):
        commands.add_parser(name)
    for name in ("messages", "play", "score"):
        cmd = commands.add_parser(name)
        cmd.add_argument("case", choices=[f"Q{i:02d}" for i in range(1, 13)])
        if name == "score":
            cmd.add_argument("--response", help="Selection JSON. Defaults to standard input.")
            continue
        cmd.add_argument("--condition", choices=("direct", "given_rules", "direct20", "skill"), default="direct")
        cmd.add_argument("--skill-file", type=Path)
        if name == "messages":
            cmd.add_argument("--protocol", choices=("interactive", "selection"), default="interactive")
    args = cli.parse_args()
    instance = args.instance
    if args.command == "instances":
        print("\n".join(INSTANCES))
        return
    if args.command == "histories":
        for row in histories(instance):
            print(json.dumps(row))
        return
    if args.command in ("verify", "verify-suite"):
        from .history import verify_history
        from .verify import verify, verify_suite
        if not __debug__:
            cli.error("Run verification without -O to enable assertions.")
        result = verify_suite() if args.command == "verify-suite" else {**verify(instance), **verify_history(instance)}
        print(json.dumps(result, indent=2))
        return
    if args.command == "score":
        response = args.response if args.response is not None else sys.stdin.read()
        print(json.dumps(score(instance, args.case, response)))
        return
    try:
        skill = args.skill_file.read_text(encoding="utf-8") if args.skill_file else None
        prompt = opening(instance, args.case, args.condition, protocol=getattr(args, "protocol", "interactive"), skill=skill)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
    if args.command == "messages":
        print(json.dumps(prompt, indent=2, ensure_ascii=False))
        return
    for message in prompt:
        print(message["role"].upper(), message["content"], sep="\n", end="\n\n", flush=True)
    room = Room()
    while room.status == "open":
        line = sys.stdin.readline()
        if not line:
            cli.error("Input ended before ready or exhaustion of the call budget.")
        print("Observation", json.dumps(room.step(line)), sep="\n", flush=True)
    print(json.dumps(grade(room, required_ids(instance, args.case))))


if __name__ == "__main__":
    main()
