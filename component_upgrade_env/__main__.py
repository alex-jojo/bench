import argparse
import json
from pathlib import Path
from .core import Episode, messages
from .dataset import build, induction_messages, verify
from .fixtures import CASES


def main():
    parser = argparse.ArgumentParser(description="CU01 component upgrade environment")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify")
    commands.add_parser("show-induction", help="Show the skill-writing prompt with the public training histories")
    commands.add_parser("build").add_argument("out", type=Path)
    audit = commands.add_parser("audit")
    audit.add_argument("run", type=Path)
    for name in ("show","play"):
        p = commands.add_parser(name)
        p.add_argument("case", choices=[c["work_order_id"] for c in CASES])
        p.add_argument("--condition", choices=["direct", "given_rules", "skill"], default="direct")
        p.add_argument("--skill-file", type=Path, help="English skill text for the skill condition")
    args = parser.parse_args()
    if args.command == "verify":
        print(json.dumps(verify()[2],indent=2))
    elif args.command == "build":
        print(json.dumps(build(args.out),indent=2))
    elif args.command == "show-induction":
        training_file = Path(__file__).parent / "data/fixtures_v3/public/training.jsonl"
        with training_file.open(encoding="utf-8") as stream:
            trajectories = [json.loads(line) for line in stream if line.strip()]
        print(json.dumps(induction_messages(trajectories), indent=2))
    elif args.command == "audit":
        from .audit import audit, report
        print(report(audit(args.run)),end="")
    else:
        case = next(c for c in CASES if c["work_order_id"] == args.case)
        if (args.condition == "skill") != bool(args.skill_file):
            parser.error("--condition skill requires --skill-file and only that condition accepts it")
        context = args.skill_file.read_text(encoding="utf-8") if args.skill_file else ""
        if args.skill_file and not context.strip():
            parser.error("--skill-file must contain a skill")
        print(json.dumps(messages(case, args.condition, context), indent=2), flush=True)
        if args.command == "play":
            ep = Episode(case)
            while not ep.done:
                print(json.dumps(ep.step(input())),flush=True)


if __name__ == "__main__":
    main()
