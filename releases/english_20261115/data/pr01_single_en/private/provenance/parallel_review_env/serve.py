"""JSONL interface. Default test mode hides process and terminal correctness."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .core import BUDGET, Session
from .fixtures import example


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _invalid_constant(value):
    raise ValueError("invalid JSON constant")


def decode(text):
    return json.loads(text, object_pairs_hook=_unique_object, parse_constant=_invalid_constant)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sources = parser.add_mutually_exclusive_group()
    sources.add_argument("--case", type=Path, help="backend case JSON, kept outside the learner context")
    sources.add_argument("--example", choices=("all_valid", "account_issue"), default="account_issue",
                         help="small developer fixture; not benchmark data")
    parser.add_argument("--training", action="store_true", help="show per-call process feedback and terminal success")
    parser.add_argument("--feedback", action="store_true", help="compatibility spelling; requires --training, which already shows feedback")
    parser.add_argument("--max-steps", type=int, default=BUDGET, help="tool-call budget, including submission and malformed calls; default 6")
    args = parser.parse_args(argv)
    if args.feedback and not args.training:
        parser.error("test episodes cannot expose process feedback; use --training for development")
    try:
        case = decode(args.case.read_text(encoding="utf-8")) if args.case else example(args.example)
        session = Session(case, training=args.training, budget=args.max_steps)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))

    def emit(value):
        print(json.dumps(value, ensure_ascii=False, allow_nan=False), flush=True)

    emit(session.initial())
    for line in sys.stdin:
        try:
            call = decode(line)
            if (not isinstance(call, dict) or set(call) != {"tool", "arguments"}
                    or not isinstance(call["tool"], str) or not isinstance(call["arguments"], dict)):
                raise ValueError("expected exactly tool:string and arguments:object")
        except (ValueError, TypeError):
            event = session.format_error()
        else:
            event = session.step(call["tool"], call["arguments"])
        emit(event)
        if session.done:
            return 0
    # EOF is an interrupted interaction, not an invented submission/exhaustion.
    print("Input closed before episode completion.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    raise SystemExit(main())
