"""Offline exact-board scoring of one prediction per frozen question."""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

from .session import DEFAULT_DATA, read_questions, strict_json, validate_prediction


# Compatibility export: existing callers keep importing evaluate.score.
from .scoring import score


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", default=DEFAULT_DATA, type=Path)
    parser.add_argument("--instance")
    parser.add_argument("--predictions", required=True, type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    rows = [strict_json(line) for line in args.predictions.read_text(encoding="utf-8").splitlines() if line.strip()]
    result = score(args.data, rows, instance=args.instance)
    text = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        with args.out.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    else:
        print(text, end="")


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    main()
