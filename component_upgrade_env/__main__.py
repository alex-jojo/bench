import argparse
import json
from pathlib import Path
from .installation import Episode, messages
from .install_dataset import SUITE_EDITION, build, build_suite, cases_for, induction_messages, verify, verify_suite
from .install_profiles import INSTANCES


def main():
    parser = argparse.ArgumentParser(description="Locked-release installation suite")
    orders = {c["work_order_id"]: c for c in cases_for(INSTANCES)}
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify").add_argument("--instance", choices=INSTANCES)
    induction = commands.add_parser("show-induction", help="Show one supplier's public training histories")
    induction.add_argument("--instance", choices=INSTANCES, default="CU01")
    builder = commands.add_parser("build")
    builder.add_argument("out", type=Path)
    builder.add_argument("--instance", choices=INSTANCES)
    audit = commands.add_parser("audit")
    audit.add_argument("run", type=Path)
    for name in ("show","play"):
        p = commands.add_parser(name)
        p.add_argument("case", choices=orders)
        p.add_argument("--condition", choices=["direct", "given_rules", "skill"], default="direct")
        p.add_argument("--skill-file", type=Path, help="English skill text for the skill condition")
    args = parser.parse_args()
    if args.command == "verify":
        result = verify(args.instance)[2] if args.instance else verify_suite()
        print(json.dumps(result, indent=2))
    elif args.command == "build":
        result = build(args.out, args.instance) if args.instance else build_suite(args.out)
        print(json.dumps(result, indent=2))
    elif args.command == "show-induction":
        training_file = Path(__file__).parent / "data" / SUITE_EDITION / args.instance / "public/training.jsonl"
        with training_file.open(encoding="utf-8") as stream:
            trajectories = [json.loads(line) for line in stream if line.strip()]
        print(json.dumps(induction_messages(trajectories), indent=2))
    elif args.command == "audit":
        from .audit import audit, report
        print(report(audit(args.run)),end="")
    else:
        case = orders[args.case]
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
