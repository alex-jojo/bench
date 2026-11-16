"""Deterministic mail sessions. No model, tokenizer or network dependencies."""
from __future__ import annotations
import copy
import json
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from .catalog import TOOLS, ONE_STEP_TOOLS
    from .dataset import MailDataset
    from .io_utils import read_json, write_json
    from .policy import LABELS
    from .scoring import score
else:
    from catalog import TOOLS, ONE_STEP_TOOLS
    from dataset import MailDataset
    from io_utils import read_json, write_json
    from policy import LABELS
    from scoring import score

class EmailEnvironment:
    def __init__(self, data, run_dir=None, max_calls=80, limit=None, feedback="record_only", metadata=None,
                 *, instance=None, case=None, split=None):
        if type(max_calls) is not int or max_calls < 1:
            raise ValueError("max_calls must be a positive integer")
        if feedback not in ("record_only", "label_after_submit", "classification_correctness_only_v1"):
            raise ValueError("invalid feedback mode")
        dataset = MailDataset(data, instance=instance, split=split)
        self.data = dataset.root
        rows = dataset.messages(case)
        if limit is not None:
            if type(limit) is not int or not 1 <= limit <= len(rows):
                raise ValueError("invalid email limit")
            rows = rows[:limit]
        self.messages = {m["id"]: m for m in rows}
        key = dataset.expected()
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
                "mailbox_sha256": dataset.public_sha256()})
            self.record("environment_start", self.observation())

    def observation(self):
        return {"task": "Classify each email in the current batch as P0, P1, P2, or P3, then call finish.",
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
            lines = ["# Interaction log", "", "The manifest identifies the caller. Entries below record the calls received.", ""]
            fence = chr(96) * 3
            for raw in (self.run_dir / "trace.jsonl").read_text(encoding="utf-8").splitlines():
                event = json.loads(raw)
                if event["event"] == "tool_call":
                    p = event["payload"]
                    lines += [f"## Call {p['index']}: {p['tool']}", "", fence + "json",
                              json.dumps(p, ensure_ascii=False, indent=2), fence, ""]
                elif event["event"] == "assistant_message":
                    lines += ["## Agent output", "", fence + "text", event["payload"]["content"], fence, ""]
            (self.run_dir / "trace.md").write_text("\n".join(lines), encoding="utf-8")
        return report


class OneStepEmailEnvironment(EmailEnvironment):
    def __init__(self, data, run_dir=None, metadata=None, *, instance=None, case=None, split=None):
        dataset = MailDataset(data, instance=instance, split=split)
        messages = dataset.messages(case)
        if len(messages) != 1:
            raise ValueError('One-step classification requires exactly one email')
        self.public_initial = None
        if dataset.format == "questions":
            initial = next(q["initial_observation"] for q in dataset.questions() if q["id"] == messages[0]["id"])
            if initial.get("feedback_mode") == "classification_correctness_only_v1":
                self.public_initial = initial
        mode = self.public_initial["feedback_mode"] if self.public_initial else "record_only"
        super().__init__(data, run_dir, max_calls=1, feedback=mode, metadata=metadata,
                         instance=instance, case=case, split=split)

    def observation(self):
        if self.public_initial is not None:
            return {**copy.deepcopy(self.public_initial), "terminal": self.closed}
        return {'task': 'Classify the complete email below as P0, P1, P2, or P3. Submit once to end the task.',
                'email': copy.deepcopy(next(iter(self.messages.values()))),
                'email_count': 1, 'feedback_mode': self.feedback, 'terminal': self.closed}

    def _execute(self, name, args):
        if name != 'submit_priority':
            raise ValueError('The only available action is submit_priority')
        result = super()._execute(name, args)
        self.closed, self.end_reason = True, 'submitted'
        result['terminal'] = True
        if self.public_initial is not None:
            correct = self.expected[args['email_id']] == args['priority']
            result.update(label_correct=correct, task_success=correct)
        return result
