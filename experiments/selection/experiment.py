"""Public inputs for single-response multi-select skill construction."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

from functools import cached_property
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent

BENCH = HERE.parents[1]

METHODS = HERE.parent / "gift_methods"

ROOT = Path(os.environ.get("BENCH_RUN_DIR", BENCH / "results" / HERE.name)).resolve()
from multi_select import instance_dir
from skill_experiments.pr01_suite_adapter import PR01SuiteAdapter
import multi_select
from gift_box_env.dataset import format_records as gift_records
from skill_experiments.induction_prompts import induction_system

FAMILIES = {"GB": "Gift-box packing", "PR": "Supplier review",
            "MR": "Meeting-room setup", "OL": "Onboarding letter"}

NAMES = {f"{prefix}{n:02d}":name for prefix,name in FAMILIES.items() for n in range(1,13)}

DATA = {i: instance_dir(i) for i in NAMES if not i.startswith("PR")}

PR = PR01SuiteAdapter(BENCH / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data")


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def block(role, content):
    return {"role": role, "content": content}


def compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


class Env:
    protocol = "selection"
    record_mode = "combined"
    allow_grouped_success_reports = True
    def __init__(self, inst):
        self.inst = inst
        self.system = multi_select.system_message(inst)
        self.base = ROOT / "results" / inst
        if inst.startswith("PR"):
            self.train = PR.training(inst)
            self.tests = PR.questions(inst)
        else:
            history_path = DATA[inst] / "public/training/trajectories.jsonl"
            self.train = rows(history_path) if history_path.is_file() else []
            self.tests = rows(DATA[inst] / "public/test/questions.jsonl")
        assert len(self.train) in (0,20) and len(self.tests)==12

    def training(self, instance):
        return self.train
    def training_id(self, row):
        return row["id"]
    def success(self, row):
        return row.get("outcome", row)["task_success"]
    def history(self, row):
        if not self.inst.startswith("OL"): return row
        # The append-only draft is reconstructed exactly from these calls and feedback.
        return {**row, "steps":[{**s,"observation":{k:v for k,v in s["observation"].items() if k!="draft"}}
                                for s in row["steps"]], "final_draft":row["steps"][-1]["observation"]["draft"]}
    @cached_property
    def skill_context(self):
        from multi_select import learning_rules
        return learning_rules(self.inst, self.protocol, self.train)

    def induction(self, rid=None):
        if len(self.train)!=20: raise ValueError("Twenty public training trajectories are required")
        records = [self.history(row) for row in self.train if rid is None or row["id"] == rid]
        if rid is not None and len(records) != 1:
            raise ValueError(f"Unknown or duplicate training trajectory: {rid}")
        public = ("Use the recorded profile and evidence for each candidate to select the complete set of "
                  "applicable IDs for a new profile. With one record, keep inclusion and exclusion evidence "
                  "specific to that profile. Across records, infer the inclusion condition for each candidate.\n\n"
                  + self.skill_context)
        if self.inst.startswith("PR"):
            public += "\n\n" + PR.prompts.INSPECTION_EVIDENCE
            evidence = PR.prompts.render_log(records, for_skill_creation=True)
        elif self.inst.startswith("GB"):
            evidence = gift_records(records)
        else:
            evidence = "\n".join(compact(row) for row in records)
        return [block("system", induction_system(public, single=rid is not None)),
                block("user", evidence)]

    def rules(self):
        return multi_select.policy(self.inst)

    def question(self, q):
        return multi_select.question(self.inst, q["id"])

    def messages(self, q, method, context):
        if method in ("direct", "given_rules", "direct20"):
            return multi_select.messages(self.inst, q["id"], method)
        return multi_select.messages(self.inst, q["id"], "skill", skill=context)
