"""Explicit prepare/preflight/run commands; prepare never sends model requests."""
import argparse
import json

from .core import prepare


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("prepare", help="Import existing complete first finals; CPU only")
    p.add_argument("--config", required=True)
    p.add_argument("--out", required=True)
    p = sub.add_parser("preflight", help="Count initial Analyzer inputs with the actual local tokenizer")
    p.add_argument("--prepared", required=True)
    p.add_argument("--tokenizer", required=True)
    p.add_argument("--receipt", required=True)
    p = sub.add_parser("run", help="Explicit model calls for offline consolidation; no environment execution")
    p.add_argument("--prepared", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--runtime", required=True)
    p.add_argument("--groups", nargs="+")
    p.add_argument("--include-legacy", action="store_true")
    args = parser.parse_args(argv)
    if args.command == "prepare":
        result = prepare(args.config, args.out)
        summary = {"new_model_calls": 0, "groups": [{k: g[k] for k in ("key", "status")} for g in result["groups"]]}
    elif args.command == "preflight":
        from .bridge import preflight
        result = preflight(args.prepared, args.tokenizer, args.receipt)
        summary = {"passed": result["passed"], "initial_groups": len(result["rows"]), "new_model_calls": 0}
    else:
        from .bridge import run
        summary = run(args.prepared, args.out, args.runtime, args.groups, args.include_legacy)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
