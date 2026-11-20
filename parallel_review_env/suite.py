"""Instance-local policies and partial report scoring for the PR01 suite."""
from collections import Counter
from copy import deepcopy

from .core import Session

SCORE_VERSION = "pr01_report_noextra_v3"


def validate_policy(policy):
    if not isinstance(policy, dict) or set(policy) != {"settlement", "data", "onsite"}:
        raise ValueError("invalid instance policy")
    if policy["settlement"] not in ("S1", "S2", "S3") or policy["data"] not in ("E1", "E2") or policy["onsite"] not in ("F1", "F2"):
        raise ValueError("unknown policy parameter")


def required_checks(profile, policy):
    validate_policy(policy)
    target_region = {"S1": "overseas", "S3": "domestic"}.get(policy["settlement"])
    required = {"A", "B"}
    if target_region is None or profile["settlement_region"] == target_region:
        required.add("C" if profile["settlement_channel"] == "direct" else "D")
    if profile["data_access"] in ({"personal"} if policy["data"] == "E1" else {"anonymous", "personal"}):
        required.add("E")
    if profile["onsite_service"] and (policy["onsite"] == "F1" or profile["supplier_tier"] == "premium"):
        required.add("F")
    return required


def report_score(report, required, observed, valid):
    if not valid:
        return {"report_partial_score": 0.0, "correct_reported_items": 0, "extra_reported_items": 0,
                "required_report_items": len(required), "report_score_version": SCORE_VERSION}
    counts = Counter(row["check_id"] for row in report["checks"])
    extra = sum(n if c not in required else max(0, n-1) for c, n in counts.items())
    correct = {row["check_id"] for row in report["checks"] if row["check_id"] in required
        and row["check_id"] in observed and all(row[k] == observed[row["check_id"]][k] for k in ("finding", "evidence_id"))}
    return {"report_partial_score": (len(correct) / len(required) if extra == 0 else 0.0), "correct_reported_items": len(correct),
            "extra_reported_items": extra, "required_report_items": len(required), "report_score_version": SCORE_VERSION}


class PolicySession(Session):
    def __init__(self, case, policy, *, training=False, budget=12):
        validate_policy(policy)
        self.policy = deepcopy(policy)
        super().__init__(case, training=training, budget=budget)

    def _required(self):
        return required_checks(self._case["application"]["profile"], self.policy)

    def _grade(self, report):
        original = super()._grade(report)
        return {**original, **report_score(report, self._required(), self._observed, original["valid_report_schema"])}


def applicability_rules(policy):
    validate_policy(policy)
    settlement = {"S1": "Only overseas applications require a settlement check. Overseas/direct requires C; overseas/platform requires D. Domestic applications require neither C nor D.",
        "S2": "Every application requires one settlement check. Direct requires C; platform requires D, in both regions.",
        "S3": "Only domestic applications require a settlement check. Domestic/direct requires C; domestic/platform requires D. Overseas applications require neither C nor D."}[policy["settlement"]]
    data = "E is required exactly when data_access=personal." if policy["data"] == "E1" else "E is required exactly when data_access is anonymous or personal."
    onsite = "F is required exactly when onsite_service=true." if policy["onsite"] == "F1" else "F is required exactly when onsite_service=true AND supplier_tier=premium."
    return "\n".join(["The complete applicability policy for this organization follows.", "A and B are always required.",
        settlement, data, onsite])


def complete_rules(policy):
    return "\n".join([applicability_rules(policy), "Inspect every applicable check, in any order. Report exactly the applicable set with this episode's observed finding and evidence_id for each check.",
        "Use request_changes if any applicable finding is not consistent; otherwise approve. Inapplicable material defects do not change the decision."])
