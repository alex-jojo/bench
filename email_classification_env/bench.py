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
LABELS = ("P0", "P1", "P2", "P3")

def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def classify(x, policy):
    if set(x) != set("abcdef") or any(type(v) is not int or v not in (0, 1) for v in x.values()):
        raise ValueError("expected six integer bits a..f")
    for rule in policy["rules"]:
        if any(all(x[v] for v in term) for term in rule["any_of"]):
            return rule["label"]
    return policy["default"]

def score(payload, expected):
    if not isinstance(payload, dict) or set(payload) != {"items"} or not isinstance(payload["items"], list):
        raise ValueError('expected {"items":[{"email_id":"M001","priority":"P0"}]}')
    predictions = {}
    for item in payload["items"]:
        if not isinstance(item, dict) or set(item) - {"email_id", "priority", "reason"}:
            raise ValueError("invalid prediction fields")
        mid, label = item.get("email_id"), item.get("priority")
        if not isinstance(mid, str) or mid not in expected:
            raise ValueError(f"unknown email id: {mid!r}")
        if mid in predictions:
            raise ValueError(f"duplicate email id: {mid}")
        if label not in LABELS or not isinstance(item.get("reason", ""), str):
            raise ValueError("invalid priority or reason")
        predictions[mid] = label
    matrix = {p: {q: 0 for q in (*LABELS, "MISSING")} for p in LABELS}
    errors = []
    for mid, truth in expected.items():
        got = predictions.get(mid, "MISSING")
        matrix[truth][got] += 1
        if got != truth:
            errors.append({"email_id": mid, "expected": truth, "predicted": got})
    per_class = {}
    for p in LABELS:
        tp, support, called = matrix[p][p], sum(matrix[p].values()), sum(matrix[q][p] for q in LABELS)
        precision, recall = (tp / called if called else 0), (tp / support if support else 0)
        per_class[p] = {"support": support, "precision": precision, "recall": recall,
                        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0}
    present = [p for p in LABELS if per_class[p]["support"]]
    total, correct = len(expected), len(expected) - len(errors)
    return {"total": total, "submitted": len(predictions), "missing": total - len(predictions),
            "correct": correct, "accuracy": correct / total,
            "macro_f1": sum(per_class[p]["f1"] for p in present) / len(present),
            "balanced_accuracy": sum(per_class[p]["recall"] for p in present) / len(present),
            "macro_labels": present, "per_class": per_class, "confusion_matrix": matrix,
            "errors": errors, "reason_scored": False}

def tool(name, description, properties, required=()):
    return {"name": name, "description": description, "parameters": {
        "type": "object", "properties": properties, "required": list(required), "additionalProperties": False}}

TOOLS = [
    tool("list_emails", "分页查看邮件ID、主题、发件人和提交状态。", {
        "offset": {"type": "integer", "minimum": 0}, "limit": {"type": "integer", "minimum": 1, "maximum": 20}}),
    tool("read_email", "读取一封待分类邮件的正文与元数据。",
         {"email_id": {"type": "string"}}, ("email_id",)),
    tool("submit_priority", "提交邮件类别和可选的简短依据；每封只提交一次。", {
        "email_id": {"type": "string"}, "priority": {"type": "string", "enum": list(LABELS)},
        "reason": {"type": "string"}}, ("email_id", "priority")),
    tool("finish", "结束本次尝试；未提交邮件保留为缺失答案。", {}),
]

class EmailEnvironment:
    def __init__(self, data, run_dir=None, max_calls=80, limit=None, feedback="record_only", metadata=None):
        if type(max_calls) is not int or max_calls < 1:
            raise ValueError("max_calls must be a positive integer")
        if feedback not in ("record_only", "label_after_submit"):
            raise ValueError("invalid feedback mode")
        self.data = Path(data)
        rows = read_json(self.data / "public/mailbox.json")["messages"]
        if limit is not None:
            if type(limit) is not int or not 1 <= limit <= len(rows):
                raise ValueError("invalid email limit")
            rows = rows[:limit]
        self.messages = {m["id"]: m for m in rows}
        key = read_json(self.data / "designer/answer_key.json")["expected_priorities"]
        self.expected = {mid: key[mid] for mid in self.messages}
        self.predictions, self.calls = {}, 0
        self.max_calls, self.feedback = max_calls, feedback
        self.closed, self.end_reason = False, None
        self.run_dir = Path(run_dir) if run_dir else None
        self.metadata = metadata or {}
        if self.run_dir:
            if self.run_dir.exists():
                raise ValueError("run directory already exists; choose a new name")
            self.run_dir.mkdir(parents=True)
            write_json(self.run_dir / "manifest.json", {
                "email_ids": list(self.messages), "feedback": feedback, "max_calls": max_calls,
                "metadata": self.metadata, "pre_generated_trajectory": False,
                "mailbox_sha256": hashlib.sha256((self.data / "public/mailbox.json").read_bytes()).hexdigest()})
            self.record("environment_start", self.observation())

    def observation(self):
        return {"task": "将当前批次邮件分类为P0/P1/P2/P3，完成后调用finish。",
                "email_count": len(self.messages), "submitted_count": len(self.predictions),
                "remaining_calls": self.max_calls - self.calls, "feedback_mode": self.feedback, "terminal": self.closed}

    def record(self, event, payload):
        if self.run_dir:
            with (self.run_dir / "trace.jsonl").open("a", encoding="utf-8") as handle:
                handle.write(json.dumps({"time": datetime.now(timezone.utc).isoformat(),
                                         "event": event, "payload": payload}, ensure_ascii=False) + "\n")

    def _execute(self, name, args):
        if not isinstance(args, dict):
            raise ValueError("arguments must be an object")
        spec = next((s for s in TOOLS if s["name"] == name), None)
        if spec is None:
            raise ValueError("unknown tool")
        params = spec["parameters"]
        if set(args) - set(params["properties"]) or set(params["required"]) - set(args):
            raise ValueError("unknown or missing arguments")
        if name == "list_emails":
            offset, limit = args.get("offset", 0), args.get("limit", 10)
            if type(offset) is not int or offset < 0 or type(limit) is not int or not 1 <= limit <= 20:
                raise ValueError("invalid offset or limit")
            rows = list(self.messages.values())
            return {"total": len(rows), "items": [{"email_id": m["id"], "subject": m["subject"],
                     "from": m["from"], "submitted": m["id"] in self.predictions} for m in rows[offset:offset + limit]],
                    "next_offset": offset + limit if offset + limit < len(rows) else None}
        if name in ("read_email", "submit_priority"):
            mid = args["email_id"]
            if not isinstance(mid, str) or mid not in self.messages:
                raise ValueError("email not available")
            if name == "read_email":
                return json.loads(json.dumps(self.messages[mid], ensure_ascii=False))
            if mid in self.predictions:
                raise ValueError("already submitted")
            if args["priority"] not in LABELS or not isinstance(args.get("reason", ""), str):
                raise ValueError("invalid priority or reason")
            self.predictions[mid] = dict(args)
            result = {"recorded": True, "email_id": mid, "submitted_count": len(self.predictions)}
            if self.feedback == "label_after_submit":
                result["reference_priority"] = self.expected[mid]
            return result
        self.closed, self.end_reason = True, "finish"
        return {"terminal": True, "submitted_count": len(self.predictions),
                "missing_count": len(self.messages) - len(self.predictions)}

    def call(self, name, args):
        if self.closed:
            return {"error": "attempt already ended", "terminal": True}
        self.calls += 1
        try:
            result = self._execute(name, args)
        except (ValueError, TypeError, KeyError) as exc:
            result = {"error": str(exc)}
        if self.calls >= self.max_calls and not self.closed:
            self.closed, self.end_reason = True, "call_budget_exhausted"
            result.update(terminal=True, end_reason=self.end_reason)
        self.record("tool_call", {"index": self.calls, "tool": name, "arguments": args, "observation": result})
        if self.closed:
            self.save()
        return result

    def end(self, reason):
        if not self.closed:
            self.closed, self.end_reason = True, reason
            self.record("environment_end", {"reason": reason})
            self.save()

    def save(self):
        payload = {"items": list(self.predictions.values())}
        report = {**score(payload, self.expected), "calls": self.calls,
                  "end_reason": self.end_reason, "metadata": self.metadata}
        if self.run_dir:
            write_json(self.run_dir / "predictions.json", payload)
            write_json(self.run_dir / "report.json", report)
            lines = ["# 实际交互记录", "", "调用来源见manifest；这里只转写实际收到的调用，不预设模型身份。", ""]
            fence = chr(96) * 3
            for raw in (self.run_dir / "trace.jsonl").read_text(encoding="utf-8").splitlines():
                event = json.loads(raw)
                if event["event"] == "tool_call":
                    p = event["payload"]
                    lines += [f"## 调用 {p['index']}：{p['tool']}", "", fence + "json",
                              json.dumps(p, ensure_ascii=False, indent=2), fence, ""]
                elif event["event"] == "assistant_message":
                    lines += ["## Agent输出", "", fence + "text", event["payload"]["content"], fence, ""]
            (self.run_dir / "trace.md").write_text("\n".join(lines), encoding="utf-8")
        return report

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
