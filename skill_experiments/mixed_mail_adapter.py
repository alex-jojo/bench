"""One-step mixed mail records with explicit correctness-only feedback.

The environment contract selects upstream success/error analysis. It never
adds raw evidence to MAP, MERGE or verification, or infers a corrected label.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json

from .adapters import MailAdapter, MailEpisode, jsonl, read


class MixedMailAdapter(MailAdapter):
    name = "mail_mixed"
    record_mode = "combined"
    feedback_version = "classification_correctness_only_v1"

    def __init__(self, data, prompt_dir=None):
        default = Path(__file__).resolve().parents[1] / "email_classification_env/prompts/mail_mixed_english_v4_trace2skill"
        super().__init__(data, prompt_dir or default)

    def training(self, instance):
        path = self.root(instance) / "training20/trajectories.jsonl"
        rows = jsonl(path)
        contract = read(path.with_name("LABEL_CONTRACT.json"))
        if (contract.get("schema") != "mixed_correctness_only_synthetic_v1"
                or contract.get("trajectory_sha256") != hashlib.sha256(path.read_bytes()).hexdigest()
                or contract.get("public_feedback_version") != self.feedback_version
                or contract.get("successes") != 10 or contract.get("failures") != 10):
            raise ValueError("Mixed mail label contract is missing or mismatched")
        if len(rows) != 20 or len({r["id"] for r in rows}) != 20:
            raise ValueError("Expected twenty distinct mixed mail training records")
        if Counter(self.success(r) for r in rows) != {True: 10, False: 10}:
            raise ValueError("Expected ten successful and ten failed mail submissions")
        return rows

    def success(self, row):
        if (row.get("source") != "synthetic_author_action_with_correctness_only_offline_replay"
                or row.get("synthetic") is not True or row.get("is_real_model_rollout") is not False
                or type(row.get("model_calls")) is not int or row["model_calls"] != 0
                or row.get("contains_native_thinking") is not False
                or type(row.get("task_success")) is not bool):
            raise ValueError("Expected explicit synthetic mixed-mail provenance and outcome")
        steps = row.get("steps", [])
        if len(steps) != 1:
            raise ValueError("Mixed mail requires exactly one recorded submission")
        step = steps[0]
        action, observation = step["action"], step["observation"]
        args = action["arguments"]
        initial = row["initial_observation"]
        if (action.get("name") != "submit_priority" or args.get("email_id") != row["id"]
                or args.get("priority") not in ("P0", "P1", "P2", "P3")
                or initial.get("feedback_mode") != self.feedback_version
                or initial.get("email_count") != 1 or initial["email"].get("id") != row["id"]
                or observation.get("recorded") is not True or observation.get("terminal") is not True
                or observation.get("email_id") != row["id"]
                or type(observation.get("label_correct")) is not bool
                or type(observation.get("task_success")) is not bool
                or observation["label_correct"] != row["task_success"]
                or observation["task_success"] != row["task_success"]
                or {"reference_priority", "correct_label"} & observation.keys()):
            raise ValueError("Mixed mail record must expose consistent correctness-only feedback")
        return row["task_success"]

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [r for r in rows if r["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown mixed mail training record")
        scope = "qwen_single_trace_scope.txt" if trace_id else "qwen_all20_scope.txt"
        return [{"role": "system", "content": self.text("qwen_induction_system.txt") + "\n" + self.text(scope)},
                {"role": "user", "content": "Synthetic training trajectories with explicit correctness feedback (JSONL), preserved as recorded:\n" +
                 "\n".join(json.dumps(row, ensure_ascii=False) for row in rows)}]

    def experiences(self, instance):
        return ("These are synthetic training trajectories with both correct and incorrect submissions. "
                "Use label_correct/task_success: true confirms the submitted priority, false excludes it without revealing the correct class. "
                "A recorded acknowledgement alone does not certify correctness.\n" +
                "\n".join(json.dumps(row, ensure_ascii=False) for row in self.training(instance)))

    def analysis_messages(self, row):
        label = "success" if self.success(row) else "error"
        return [{"role": "system", "content": self.text(label + "_analysis_system.txt")},
                {"role": "user", "content": self.text(label + "_analysis_user.txt").replace(
                    "{agent_log}", json.dumps(row, ensure_ascii=False))}]

    def session(self, instance, question):
        return MixedMailEpisode(self, instance, question)

    def prompt_sources(self):
        return sorted({*super().prompt_sources(), *(self.prompt_dir / name for name in (
            "error_analysis_system.txt", "error_analysis_user.txt", "shared_public_semantics.txt"))})

    def runtime_sources(self):
        from . import adapters
        return [*super().runtime_sources(), Path(__file__), Path(adapters.__file__)]


class MixedMailEpisode(MailEpisode):
    def step(self, final, usable=True):
        result = super().step(final, usable)
        if not result["parse_error"]:
            # Submission is already terminal. Never reveal a corrected priority.
            correct = self.grade()["success"]
            result["observation"].update(label_correct=correct, task_success=correct)
        return result
