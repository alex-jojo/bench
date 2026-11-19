"""Play and verify the meeting-room benchmark."""
import argparse
import json

from .core import INSTANCES, Room, data_for, grade, messages, questions
from .history import verify_history
from .verify import verify, verify_suite


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--instance", choices=INSTANCES, default="MR01")
    commands = cli.add_subparsers(dest="command", required=True)
    commands.add_parser("verify")
    commands.add_parser("verify-suite")
    commands.add_parser("instances")
    for command in ("messages", "play"):
        parser = commands.add_parser(command)
        parser.add_argument("case", choices=[f"Q{i:02d}" for i in range(1, 13)])
        parser.add_argument("--condition", choices=("direct", "given_rules"), default="direct")
    args = cli.parse_args()
    instance = args.instance
    if args.command == "instances":
        print("\n".join(INSTANCES))
        return
    if args.command == "verify-suite":
        print(json.dumps(verify_suite(), indent=2))
        return
    if args.command == "verify":
        print(json.dumps({**verify(instance), **verify_history(instance)}, indent=2))
        return
    case = next(q for q in questions(instance) if q["id"] == args.case)
    for message in messages(case, args.condition, instance):
        print(message["role"].upper(), message["content"], sep="\n", end="\n\n")
    if args.command == "play":
        room = Room(case["initial_on"])
        while room.status == "open":
            print(json.dumps(room.step(input())), flush=True)
        target = json.loads((data_for(instance) / "private/answers.json").read_text())[args.case]
        print(json.dumps(grade(room, target)))


if __name__ == "__main__":
    main()
