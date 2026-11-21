import argparse
import json
from pathlib import Path
from .core import Episode, messages
from .dataset import build, verify
from .fixtures import CASES


def main():
    parser = argparse.ArgumentParser(description="CU01S component upgrade environment")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("verify")
    commands.add_parser("build").add_argument("out", type=Path)
    audit = commands.add_parser("audit")
    audit.add_argument("run", type=Path)
    for name in ("show","play"):
        p = commands.add_parser(name)
        p.add_argument("case", choices=[c["work_order_id"] for c in CASES])
        p.add_argument("--condition",choices=["direct","given_rules"],default="direct")
    args = parser.parse_args()
    if args.command == "verify":
        print(json.dumps(verify()[2],indent=2))
    elif args.command == "build":
        print(json.dumps(build(args.out),indent=2))
    elif args.command == "audit":
        from .audit import audit, report
        print(report(audit(args.run)),end="")
    else:
        case = next(c for c in CASES if c["work_order_id"] == args.case)
        print(json.dumps(messages(case,args.condition),indent=2),flush=True)
        if args.command == "play":
            ep = Episode(case)
            while not ep.done:
                print(json.dumps(ep.step(input())),flush=True)


if __name__ == "__main__":
    main()
