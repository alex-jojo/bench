"""Inspect or score one checkout benchmark case."""

import argparse
import json
from pathlib import Path

from .environment import CONDITIONS, DATA_DIR, LABELS, OrderEnvironment, list_instances


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", help="use a different OD dataset root")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("instances", help="list all store instances")
    for name in ("show", "messages", "submit"):
        command = commands.add_parser(name)
        command.add_argument("--instance", required=True)
        command.add_argument("--case", required=True)
        command.add_argument("--condition", choices=CONDITIONS, default="direct")
        if name == "submit":
            command.add_argument("--label", metavar="OPTION", required=True, help="one of: " + ", ".join(LABELS))
    args = parser.parse_args()
    try:
        if args.command == "instances":
            result = list_instances(args.data_dir)
        else:
            session = OrderEnvironment(args.instance, args.case, args.condition, data_dir=args.data_dir)
            if args.command == "messages":
                root = Path(args.data_dir) if args.data_dir else DATA_DIR
                if json.loads((root / "suite.json").read_bytes())["version"] == "order_checkout_balanced_en_v1":
                    from .run_mail_style import baseline_messages
                    result = baseline_messages(session, args.condition, args.instance, root)
                else:
                    result = session.messages()
            else:
                result = session.observation() if args.command == "show" else session.submit(args.label)
    except (OSError, ValueError) as error:
        parser.exit(2, f"{parser.prog}: {error}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
