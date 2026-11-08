"""Local email-classification environment. No pre-generated trajectories."""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8")
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8-sig")

ROOT = Path(__file__).resolve().parent
# Compatibility exports for existing builders and experiment runners.
if __package__:
    from .catalog import TOOLS, tool
    from .io_utils import RUNTIME_FILES, read_json, write_json
    from .policy import LABELS, classify
    from .scoring import score
    from .session import EmailEnvironment
else:
    from catalog import TOOLS, tool
    from io_utils import RUNTIME_FILES, read_json, write_json
    from policy import LABELS, classify
    from scoring import score
    from session import EmailEnvironment

def main(argv=None):
    parser = argparse.ArgumentParser(description="本地邮件分类环境；不自动调用模型或生成历史轨迹。")
    parser.add_argument("--data", type=Path, default=ROOT / "data")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("audit")
    sub.add_parser("tools")
    show = sub.add_parser("show")
    show.add_argument("--id")
    serve = sub.add_parser("serve")
    serve.add_argument("--out", type=Path, required=True)
    serve.add_argument("--max-calls", type=int, default=80)
    serve.add_argument("--limit", type=int)
    serve.add_argument("--feedback", choices=("record_only", "label_after_submit"), default="record_only")
    grade = sub.add_parser("score")
    grade.add_argument("--predictions", type=Path, required=True)
    grade.add_argument("--out", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "audit":
            if __package__:
                from .build_data import audit_dataset
            else:
                from build_data import audit_dataset
            result = audit_dataset(args.data)
        elif args.command == "tools":
            result = TOOLS
        elif args.command == "show":
            result = read_json(args.data / "public/mailbox.json")
            if args.id:
                result = next((m for m in result["messages"] if m["id"] == args.id), None)
                if result is None:
                    raise ValueError("email not found")
        elif args.command == "score":
            result = score(read_json(args.predictions),
                           read_json(args.data / "designer/answer_key.json")["expected_priorities"])
            if args.out:
                write_json(args.out, result)
        else:
            env = EmailEnvironment(args.data, args.out, args.max_calls, args.limit, args.feedback,
                                   {"source": "external_jsonl_client", "model_identity": "not_attested"})
            print(json.dumps({"observation": env.observation(), "tools": TOOLS}, ensure_ascii=False), flush=True)
            try:
                for line in sys.stdin:
                    try:
                        req = json.loads(line)
                        if not isinstance(req, dict) or "tool" not in req:
                            raise ValueError("request needs tool and arguments")
                        result = env.call(req["tool"], req.get("arguments", {}))
                    except (ValueError, TypeError, KeyError) as exc:
                        result = {"error": str(exc)}
                        env.record("invalid_jsonl_request", {"input": line.rstrip(), "error": str(exc)})
                    print(json.dumps(result, ensure_ascii=False), flush=True)
                    if env.closed:
                        break
            finally:
                env.end("input_closed")
            return 0
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
