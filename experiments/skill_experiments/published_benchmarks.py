"""Published datasets and their native benchmark adapters."""
import json
from pathlib import Path
from skill_experiments import bool_protocol
from skill_experiments.adapters import create_adapter, jsonl
from skill_experiments.family_inputs import FamilyInputs


ROOT = Path(__file__).resolve().parents[2]
BOOL = {"mail": "MX", "order": "OD", "routing": "CO", "hotel": "HT"}
FAMILY_ENVS = {
    "gb": ("multi_select", "GB", "gift-box"),
    "mr": ("multi_select", "MR", "meeting-room"),
    "ol": ("multi_select", "OL", "onboarding-letter"),
    "tank": ("state_prediction", "TK", "tank"),
    "queue_editor": ("state_prediction", "Q", "queue-editor"),
    "rail_junction": ("state_prediction", "R", "rail-junction"),
    "grouped_ledger": ("dependency", "R", "grouped-ledger"),
    "component_upgrade": ("dependency", "CU", "component-upgrade"),
    "floor_plan": ("dependency", "FP", "floor-plan"),
}
DATA = {
    "mail": ROOT / "storage/balanced_mail_order_en_v1/mail",
    "order": ROOT / "storage/balanced_mail_order_en_v1/order",
    "routing": ROOT / "tasks/boolean/code-review-routing/source/data12_balanced",
    "hotel": ROOT / "tasks/boolean/hotel-booking/source",
    "pr": ROOT / "storage/parallel_review/datasets/pr01_twelve_native_ids_20261109_v1/data",
    "puzzle": ROOT / "storage/datasets/puzzle12_short_v5",
    "workflow": ROOT / "storage/workshop/suites/w01_suite12_four_gpu6_20261109_v1/data",
    **{env: ROOT / "tasks" / family / directory / "source" for env, (family, _, directory) in FAMILY_ENVS.items()},
}


def load_adapter(env, data):
    if env in FAMILY_ENVS:
        return FamilyBenchmark(env, data)
    if env in ("order", "routing", "hotel"):
        return BooleanSuite(env, data)
    return create_adapter({"mail": "mail", "pr": "pr01_suite", "puzzle": "puzzle",
                           "workflow": "workflow_dependency"}[env], data)


class FamilyBenchmark:
    """Read one environment's published training histories without constructing a held-out suite."""

    def __init__(self, env, data):
        self.family, self.prefix, _ = FAMILY_ENVS[env]
        self.data = Path(data)
        if self.data.resolve() != DATA[env].resolve():
            raise ValueError(f"The native {env} benchmark uses its published dataset at {DATA[env]}")

    def instances(self):
        return [f"{self.prefix}{n:02}" for n in range(1, 13)]

    def inputs(self, instance):
        inputs = FamilyInputs(self.family, instance)
        if inputs.prefix != self.prefix:
            raise ValueError(f"Expected a {self.prefix} instance, got {instance}")
        return inputs

    def training(self, instance):
        return self.inputs(instance).training(instance)

    def public_rules(self, instance):
        return self.inputs(instance).public_rules(instance)

    training_id = staticmethod(FamilyInputs.training_id)

    def success(self, row):
        if self.family == "state_prediction":
            return row["reward"]
        if self.prefix == "R":
            return row["terminal"]["task_success"]
        return row.get("outcome", row)["task_success"]


class BooleanSuite:
    def __init__(self, env, data):
        self.family, self.data = BOOL[env], Path(data)
        if env in ("routing", "hotel") and self.data.resolve() != DATA[env].resolve():
            raise ValueError(f"The native {env} scorer uses its published dataset at {DATA[env]}")

    def instances(self):
        if self.family == "HT":
            from hotel_booking_env import COMPANIES
            return COMPANIES
        parent = self.data / "instances" if self.family == "OD" else self.data
        return sorted(p.name for p in parent.glob(self.family + "[0-9][0-9]") if p.is_dir())

    def training(self, instance):
        if self.family == "HT":
            return json.loads((self.data / "historical_references.json").read_bytes())[instance]["history"]
        if self.family == "OD":
            return jsonl(self.data / "instances" / instance / "training20/trajectories.jsonl")
        return jsonl(self.data / instance / "public/training20.jsonl")

    def public_rules(self, instance):
        return bool_protocol.public_rules(self.family)

    def questions(self, instance):
        if self.family == "HT":
            from hotel_booking_env import questions
            return questions(instance)
        parent = self.data / "instances" if self.family == "OD" else self.data
        return jsonl(parent / instance / "public/test12.jsonl")

    def session(self, instance, question):
        return BooleanEpisode(self, instance, question)


class BooleanEpisode:
    max_calls = 1

    def __init__(self, suite, instance, question):
        self.suite, self.instance, self.question = suite, instance, question
        self.done = False

    def messages(self, kind, context):
        fields = ("task", bool_protocol.INPUT_FIELDS[self.suite.family], "options")
        return bool_protocol.messages(self.suite.family, {k: self.question[k] for k in fields}, kind, context)

    def step(self, final, usable=True):
        if self.done:
            raise RuntimeError("This question has already been answered")
        qid = self.question["id"]
        label = bool_protocol.parse_label(final, self.question["options"]) if usable else None
        correct = False
        if label is not None:
            if self.suite.family == "OD":
                from order_checkout_env.environment import OrderEnvironment
                episode = OrderEnvironment(self.instance, qid, data_dir=self.suite.data)
                correct = episode.submit(label)["label_correct"]
            elif self.suite.family == "CO":
                from code_review_routing_pilot.episode import score
                correct = score(self.instance, qid, final, balanced=True)["correct"]
            else:
                from hotel_booking_env import score
                correct = score(self.instance, self.question, final)["task_success"]
        self.result = {"success": correct, "valid": label is not None}
        self.done = True
        return {"call": {"label": label}, "parse_error": None if label is not None else "Invalid submission",
                "observation": {"correct": correct}}

    def grade(self):
        return self.result
