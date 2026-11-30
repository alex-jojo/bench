"""Checkout evidence and prompts for offline skill construction."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

import json
from pathlib import Path
from order_checkout_env.environment import DATA_DIR, training_trajectories
from order_checkout_env.public_structure import PUBLIC_STRUCTURE, with_public_structure
from skill_experiments.bool_protocol import SKILL_SCHEMA, SKILL_SOURCE, skill_outcome, skill_trajectory

ROOT = Path(__file__).absolute().parents[4]

TRACES = DATA_DIR / "instances"
PROFILE = Path(__file__).absolute().with_name("checkout_trace2skill_profile.json")


def read(path):
    return json.loads(path.read_bytes())


class CheckoutEvidence:
    record_mode = "combined"
    skill_schema = SKILL_SCHEMA

    def __init__(self, profile, evidence_root):
        self.profile = read(profile)
        self.evidence_root = evidence_root

    def instances(self):
        return sorted(path.name for path in self.evidence_root.glob("OD[0-9][0-9]") if path.is_dir())

    def public_rules(self, instance):
        return PUBLIC_STRUCTURE

    def seed(self):
        return self.profile["initial_SKILL.md"]

    def evolution_system(self, stage):
        return self.profile[stage + "_system.txt"] + "\n\n" + PUBLIC_STRUCTURE

    def training(self, instance):
        return training_trajectories(self.evidence_root / instance / "training20")

    def success(self, row):
        if set(row) == {"id", "initial_observation", "steps"}:
            return skill_outcome(row)
        step, = row["steps"]
        feedback = step["observation"]
        if (set(feedback) != {"task_success", "terminal", "label_correct"} or not feedback["terminal"]
                or feedback["label_correct"] is not row["task_success"] or feedback["task_success"] is not row["task_success"]
                or type(row["task_success"]) is not bool or set(row["initial_observation"]) != {"task", "order", "options"}):
            raise ValueError("Expected terminal correctness-only feedback")
        return row["task_success"]

    def training_id(self, row):
        return row["id"]

    def induction_messages(self, instance, trace_id=None):
        from order_checkout_env.run_skill20 import induction_messages
        rows = self.training(instance)
        if trace_id is not None:
            rows = [row for row in rows if row["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown checkout training record.")
        return induction_messages(rows)

    def analysis_messages(self, row):
        kind = "success" if self.success(row) else "error"
        if "synthetic" in row:
            row = skill_trajectory("OD", row)
        body = self.profile[kind + "_analysis_user.txt"].replace("{agent_log}", json.dumps(row, ensure_ascii=False))
        return with_public_structure([{"role": "system", "content": self.profile[kind + "_analysis_system.txt"]},
                {"role": "user", "content": SKILL_SOURCE + "\n" + body}])
