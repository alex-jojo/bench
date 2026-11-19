"""Print public messages or score one hotel-booking response."""

import argparse
import json
import sys

from . import CASES, COMPANIES, messages, questions, score


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("messages", "score"))
    parser.add_argument("company", choices=COMPANIES)
    parser.add_argument("case", choices=CASES)
    args = parser.parse_args()
    question = next(q for q in questions(args.company) if q["id"] == args.case)
    if args.command == "messages":
        result = messages(question)
    else:
        result = score(args.company, question, sys.stdin.read())
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
