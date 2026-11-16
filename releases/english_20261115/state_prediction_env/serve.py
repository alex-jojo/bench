"""Emit one public question, read one prediction, then end without score feedback."""
import argparse
import json
import sys

from .session import DEFAULT_DATA, PredictionSession


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default=DEFAULT_DATA)
    parser.add_argument("--case", default="T01")
    parser.add_argument("--instance")
    args = parser.parse_args(argv)
    session = PredictionSession.load(args.data, args.case, instance=args.instance)
    print(json.dumps(session.initial(), ensure_ascii=False), flush=True)
    line = sys.stdin.readline()
    if line:
        print(json.dumps(session.submit_text(line), ensure_ascii=False), flush=True)


if __name__ == "__main__":
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    main()
