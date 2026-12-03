"""Native readers and public observations for the Boolean family."""
import json
from pathlib import Path

from . import bool_protocol
from .adapters import MailAdapter, jsonl
from .case_queries import email_text


ROOT = Path(__file__).resolve().parents[2]


class RoutingHotelEvidence:
    record_mode = "combined"
    skill_schema = bool_protocol.SKILL_SCHEMA

    def __init__(self, environment):
        from code_review_routing_pilot import episode
        from hotel_booking_env import ROOT as hotel_root
        self.environment = environment
        folder = episode.DATA.parent if environment == "CO" else hotel_root
        self.profile = json.loads((folder / "skill_profile.json").read_bytes())
        self.structure = bool_protocol.public_structure(environment)

    def instances(self):
        from code_review_routing_pilot.episode import FULL_REPOSITORIES
        from hotel_booking_env import COMPANIES
        return FULL_REPOSITORIES if self.environment == "CO" else COMPANIES

    def training(self, instance):
        if instance not in self.instances():
            raise ValueError("Unknown Boolean instance.")
        if self.environment == "CO":
            from code_review_routing_pilot import episode
            folder = episode.DATA.with_name("data12_balanced") / instance / "public"
            records = episode.read_rows(folder / "training20.jsonl")
        else:
            from hotel_booking_env import ROOT as hotel_root, questions
            records = json.loads((hotel_root / "historical_references.json").read_bytes())[instance]["history"]
        # Current histories carry their own task and label catalog. Older records use
        # the same instance-wide public metadata stored with the public questions.
        public = next((r["initial_observation"] for r in records if "initial_observation" in r), None)
        if public is None:
            public = episode.read_rows(folder / "test12.jsonl")[0] if self.environment == "CO" else questions(instance)[0]
        rows = [bool_protocol.skill_trajectory(self.environment, row, task=public["task"], options=public["options"])
                for row in records]
        if ([r["id"] for r in rows] != [f"H{i:02}" for i in range(1, 21)]
                or sum(self.success(r) for r in rows) != 10):
            raise ValueError("Expected twenty distinct ordered demonstrations with balanced feedback.")
        return rows

    @staticmethod
    def training_id(row):
        return row["id"]

    success = staticmethod(bool_protocol.skill_outcome)

    def public_rules(self, instance):
        return bool_protocol.public_rules(self.environment)

    def seed(self):
        return self.profile["initial_SKILL.md"]

    def evolution_system(self, stage):
        return (self.profile[stage + "_system.txt"] + "\n\n" + self.structure).rstrip()

    def analysis_messages(self, row):
        outcome = "success" if self.success(row) else "error"
        body = self.profile[outcome + "_analysis_user.txt"].replace("{agent_log}", json.dumps(row, ensure_ascii=False))
        return [{"role": "system", "content": self.evolution_system(outcome + "_analysis")},
                {"role": "user", "content": bool_protocol.SKILL_SOURCE + "\n" + body}]

    def induction_messages(self, instance, trace_id=None):
        rows = self.training(instance)
        if trace_id is not None:
            rows = [r for r in rows if r["id"] == trace_id]
            if len(rows) != 1:
                raise ValueError("Unknown training record.")
        return bool_protocol.induction_messages(self.environment, rows)


def native_evidence(instance):
    family = instance[:2]
    if family == "MX":
        adapter = MailAdapter(ROOT / "storage/balanced_mail_order_en_v1/mail")
    elif family == "OD":
        from order_checkout_env.run_trace2skill import CheckoutEvidence, PROFILE, TRACES
        adapter = CheckoutEvidence(PROFILE, TRACES)
    elif family in ("CO", "HT"):
        adapter = RoutingHotelEvidence(family)
    else:
        raise ValueError("Select an MX, OD, CO or HT instance.")
    if instance not in adapter.instances():
        raise ValueError("Unknown Boolean instance.")
    return adapter


def public_observations(instance, adapter):
    """Load only the native public observations used by the twelve held-out cases."""
    family = instance[:2]
    if family == "MX":
        return {q["id"]: dict(q["initial_observation"], options=list(bool_protocol.PRIORITIES))
                for q in adapter.questions(instance)}
    if family == "OD":
        rows = jsonl(adapter.evidence_root / instance / "public/test12.jsonl")
    elif family == "CO":
        from code_review_routing_pilot.episode import DATA
        rows = jsonl(DATA.with_name("data12_balanced") / instance / "public/test12.jsonl")
    else:
        from hotel_booking_env import questions
        rows = questions(instance)
    field = bool_protocol.INPUT_FIELDS[family]
    return {q["id"]: {key: q[key] for key in ("task", field, "options")} for q in rows}


def retrieval_text(family, observation):
    if family == "MX":
        return email_text(observation["email"])
    value = observation[bool_protocol.INPUT_FIELDS[family]]
    return value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, sort_keys=True)


def boolean_creation_inputs(family, observation, rules):
    # The mail task banner includes an instruction to submit immediately.
    task = bool_protocol.TASKS["MX"][0] if family == "MX" else observation["task"]
    return {"query": task + "\n\n" + retrieval_text(family, observation),
            "context": rules, "initial_observation": json.dumps({**observation, "task": task}, ensure_ascii=False),
            "action_space": json.dumps({"allowed_values_for_label": observation["options"]})}
