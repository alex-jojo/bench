"""Deterministic backend. No network, model calls, filesystem actions or datasets."""
from __future__ import annotations

import copy

from .catalog import CHECKS, FAILURE_CODES, REQUEST, tool_schema

BUDGET = 6
PROFILE_FIELDS = {
    "settlement_region": ("domestic", "overseas"),
    "settlement_channel": ("direct", "platform"),
    "data_access": ("none", "anonymous", "personal"),
    "onsite_service": (False, True),
    "supplier_tier": ("standard", "premium"),
}
FACT_TYPES = {
    "A": {"applicant_name": str, "credential_name": str},
    "B": {"applicant_entity_id": str, "account_owner_entity_id": str},
    "C": {"certificate_number": str, "issuer_verified": bool, "valid_on_application_date": bool},
    "D": {"applicant_entity_id": str, "authorized_entity_id": str, "signature_verified": bool},
    "E": {"terms_present": list},
    "F": {"applicant_entity_id": str, "employer_entity_id": str, "qualification_valid": bool},
}


def required_checks(profile):
    """Author/backend policy. Never include this function or its result in test messages."""
    required = {"A", "B"}
    if profile["settlement_region"] == "overseas":
        required.add("C" if profile["settlement_channel"] == "direct" else "D")
    if profile["data_access"] == "personal":
        required.add("E")
    if profile["onsite_service"]:
        required.add("F")
    return required


def _keys(value, expected, label):
    if not isinstance(value, dict) or set(value) != set(expected):
        raise ValueError(f"{label}: expected fields {', '.join(expected)}")


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _has_legacy_checks(case):
    application = case.get("application") if isinstance(case, dict) else None
    handles = application.get("material_handles") if isinstance(application, dict) else None
    return isinstance(handles, dict) and ("X" in handles or "Y" in handles)


def validate_case(case):
    if _has_legacy_checks(case):
        from pr01_xy_english.runtime.parallel_review_env.core import validate_case as validate_legacy_case
        return validate_legacy_case(case)
    return _validate_native_case(case)


def _validate_native_case(case):
    """Reject malformed backend configuration before opening an episode."""
    _keys(case, ("application", "materials"), "case")
    app = case["application"]
    _keys(app, ("application_id", "supplier_name", "profile", "material_handles"), "application")
    if not all(_text(app[k]) for k in ("application_id", "supplier_name")):
        raise ValueError("application identifiers must be nonempty strings")
    _keys(app["profile"], PROFILE_FIELDS, "profile")
    for key, values in PROFILE_FIELDS.items():
        value = app["profile"][key]
        if value not in values or (key == "onsite_service" and type(value) is not bool):
            raise ValueError("invalid profile field: " + key)
    handles = app["material_handles"]
    _keys(handles, CHECKS, "material_handles")
    if not all(_text(v) for v in handles.values()) or len(set(handles.values())) != len(CHECKS):
        raise ValueError("each check must have a distinct material handle")
    _keys(case["materials"], handles.values(), "materials")
    for check, handle in handles.items():
        record = case["materials"][handle]
        _keys(record, ("check_id", "facts"), "material")
        if record["check_id"] != check:
            raise ValueError("material handle belongs to a different check")
        facts = record["facts"]
        _keys(facts, FACT_TYPES[check], "facts for " + check)
        for field, kind in FACT_TYPES[check].items():
            value = facts[field]
            if type(value) is not kind:
                raise ValueError(f"{check}.{field}: expected {kind.__name__}")
            if kind is str and not _text(value):
                raise ValueError(f"{check}.{field}: empty string")
            if kind is list and (not all(_text(x) for x in value) or len(value) != len(set(value))):
                raise ValueError(f"{check}.{field}: expected unique nonempty strings")


def inspect_material(check, facts):
    """Material validity only; independent of the application profile and other checks."""
    if check == "A":
        passed = facts["applicant_name"] == facts["credential_name"]
    elif check == "B":
        passed = facts["applicant_entity_id"] == facts["account_owner_entity_id"]
    elif check == "C":
        passed = bool(facts["certificate_number"]) and facts["issuer_verified"] and facts["valid_on_application_date"]
    elif check == "D":
        passed = facts["applicant_entity_id"] == facts["authorized_entity_id"] and facts["signature_verified"]
    elif check == "E":
        passed = {"purpose_limitation", "access_control", "deletion"} <= set(facts["terms_present"])
    elif check == "F":
        passed = facts["applicant_entity_id"] == facts["employer_entity_id"] and facts["qualification_valid"]
    else:
        raise ValueError("unknown check")
    return "consistent" if passed else FAILURE_CODES[check]


class Session:
    """One isolated episode. step()/initial() return learner-visible messages only.

    training=True exposes process rewards. Test messages hide all scoring,
    including final correctness. evaluation() is an author-only backend API.
    No trajectory is generated, saved, or exported by this class.
    """

    def __new__(cls, case, *args, training=False, budget=BUDGET, **kwargs):
        # Historical eight-check cases use content-addressed evidence IDs. The
        # six-check suite retains its native short IDs and per-organization policy.
        if cls is Session and _has_legacy_checks(case):
            from pr01_xy_english.runtime.parallel_review_env.core import Session as LegacySession
            return LegacySession(case, training=training, budget=budget)
        return super().__new__(cls)

    def __init__(self, case, *, training=False, budget=BUDGET):
        _validate_native_case(case)
        if type(training) is not bool:
            raise ValueError("training must be bool")
        if type(budget) is not int or budget < 1:
            raise ValueError("budget must be a positive integer")
        self._case = copy.deepcopy(case)
        self.training = training
        self.budget = budget
        self.reset()

    def reset(self):
        self.calls = 0
        self.completed_checks = set()
        self._observed = {}
        self.done = False
        self.termination_reason = None
        self._evaluation = None
        self._last_reward = 0
        return self.initial()

    @property
    def points(self):
        return len(self.completed_checks & self._required())

    def _required(self):
        return required_checks(self._case["application"]["profile"])

    def initial(self):
        message = {
            "environment": "PR01_v1",
            "request": REQUEST,
            "application": copy.deepcopy(self._case["application"]),
            "tools": tool_schema(),
            "tool_call_budget": self.budget,
            "protocol": (
                "Return one JSON object with tool and arguments per turn. Each call uses one unit of budget, including invalid calls. "
                "inspect is read-only. All checks are directly available in any order. Calling submit_report ends the episode. "
                "If you have not submitted by call 6, the budget expires. You may submit on call 6."
            ),
        }
        if self.budget != BUDGET:
            message["protocol"] = message["protocol"].replace("call 6", f"call {self.budget}")
        if self.training:
            message["feedback_contract"] = {
                "unit_reward": 1,
                "max_points": len(self._required()),
                "rule": "The first successful inspection of an applicable check for this application earns one point, including when it finds a material defect. Repeated, inapplicable or unsuccessful checks earn zero. Submission adds no process points.",
            }
        return message

    def _validate_arguments(self, tool, arguments):
        if tool not in ("inspect", "submit_report"):
            raise ValueError("unknown tool")
        expected = ("application_id", "check_id") if tool == "inspect" else ("application_id", "report")
        _keys(arguments, expected, "arguments")
        if arguments["application_id"] != self._case["application"]["application_id"]:
            raise ValueError("application_id must be the current application")
        if tool == "inspect":
            check = arguments["check_id"]
            if not isinstance(check, str) or check not in CHECKS:
                raise ValueError("unknown check_id")
        elif not isinstance(arguments["report"], dict):
            raise ValueError("report must be an object")

    def _inspect(self, check):
        app = self._case["application"]
        handle = app["material_handles"][check]
        facts = self._case["materials"][handle]["facts"]
        # Issue a native episode-local ID on the first inspection of a check.
        # Repeated inspections reuse it; no long ID or alias table is created.
        evidence_id = (self._observed[check]["evidence_id"] if check in self._observed
                       else f"V{len(self._observed) + 1}")
        result = {
            "ok": True, "check_id": check, "material_handle": handle,
            "evidence_id": evidence_id, "facts": copy.deepcopy(facts),
            "finding": inspect_material(check, facts),
        }
        self._observed[check] = copy.deepcopy(result)
        self._last_reward = int(check in self._required() and check not in self.completed_checks)
        self.completed_checks.add(check)
        return result

    def _grade(self, report):
        required = self._required()
        valid_schema = isinstance(report, dict) and set(report) == {"checks", "decision"}
        entries = report.get("checks") if isinstance(report, dict) else None
        valid_schema = valid_schema and isinstance(entries, list)
        if valid_schema:
            valid_schema = all(
                isinstance(e, dict) and set(e) == {"check_id", "finding", "evidence_id"}
                and isinstance(e["check_id"], str) and e["check_id"] in CHECKS
                and _text(e["finding"]) and _text(e["evidence_id"])
                for e in entries
            ) and report["decision"] in ("approve", "request_changes")
        identifiers = [e["check_id"] for e in entries] if valid_schema else []
        exact_set = valid_schema and len(identifiers) == len(set(identifiers)) and set(identifiers) == required
        completed = required <= self.completed_checks
        supported = exact_set and all(
            e["check_id"] in self._observed
            and e["finding"] == self._observed[e["check_id"]]["finding"]
            and e["evidence_id"] == self._observed[e["check_id"]]["evidence_id"]
            for e in entries
        )
        expected_decision = "approve" if all(
            inspect_material(c, self._case["materials"][self._case["application"]["material_handles"][c]]["facts"]) == "consistent"
            for c in required
        ) else "request_changes"
        decision_correct = valid_schema and report["decision"] == expected_decision
        return {
            "task_success": bool(exact_set and completed and supported and decision_correct),
            "valid_report_schema": bool(valid_schema), "exact_applicable_set": bool(exact_set),
            "all_required_inspected": completed, "findings_and_evidence_correct": bool(supported),
            "decision_correct": bool(decision_correct), "expected_decision": expected_decision,
        }

    def step(self, tool, arguments):
        if self.done:
            raise RuntimeError("episode already ended; create or reset a session")
        self.calls += 1
        self._last_reward = 0
        submission = isinstance(tool, str) and tool == "submit_report"
        try:
            self._validate_arguments(tool, arguments)
            if tool == "inspect":
                observation = self._inspect(arguments["check_id"])
            else:
                self._evaluation = self._grade(arguments["report"])
                observation = {"ok": True, "accepted": True}
        except (ValueError, TypeError, KeyError) as exc:
            observation = {"ok": False, "error": str(exc)}
            if submission:
                self._evaluation = self._grade(None)
        if submission:
            self.done, self.termination_reason = True, "submitted"
        elif self.calls == self.budget:
            self.done, self.termination_reason = True, "tool_call_budget_exhausted"
            self._evaluation = self._grade(None)
        event = {
            "step": self.calls, "observation": observation,
            "remaining_calls": self.budget - self.calls, "done": self.done,
        }
        if self.done:
            event["termination_reason"] = self.termination_reason
        if self.training:
            event.update(reward=self._last_reward, cumulative_reward=self.points,
                         max_points=len(self._required()), progress=self.points / len(self._required()))
            if self.done:
                event["task_success"] = self._evaluation["task_success"]
        return copy.deepcopy(event)

    def format_error(self):
        """Malformed JSON consumes one call but is not a report submission."""
        return self.step("__invalid_json__", {})

    def evaluation(self):
        """Author-only terminal result. Do not forward this to the test agent."""
        if not self.done:
            raise RuntimeError("episode is not finished")
        return copy.deepcopy({
            **self._evaluation, "points": self.points, "max_points": len(self._required()),
            "required_checks": sorted(self._required()), "completed_checks": sorted(self.completed_checks),
            "calls": self.calls, "termination_reason": self.termination_reason,
        })
