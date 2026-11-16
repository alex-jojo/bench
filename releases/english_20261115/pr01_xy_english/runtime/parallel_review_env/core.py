"""Deterministic backend. No network, model calls, filesystem actions or datasets."""
from __future__ import annotations

import copy
import hashlib
import json

from .catalog import CHECKS, FAILURE_CODES, REQUEST, tool_schema

# Preserve content-addressed evidence IDs already cited by the translated legacy trajectories.
ENGLISH_EVIDENCE_ALIASES = {
    "0b6c5a3e6d2de5ade5d718ba": "b00fd845a8435235ce6fb849",
    "11eeecc9e40e150f54665c0e": "0ae86fd179f76c02b9e37aaf",
    "1b18d441f06509d0a3bd860a": "ad943355363573e90d5819e0",
    "2576e9f1c1612ea28f71a163": "2cb7aa8a286a444c46074d18",
    "2888cd820ecd1406868f0a58": "42facd7a9b0b2f1765ea0085",
    "293272d7b890d27a349cd73e": "587dafd7d7c2c249e5b75788",
    "2e5355285e150825fb46ddae": "ac01b0408907c15fd1946bae",
    "330117b6abcca6c3b2a27286": "d0bdb9fd69e6dc584eda1521",
    "54c3cdb3f32fe5640db09f25": "bd9a0dc5649d5d0919c7a0be",
    "63812dca5afac9486e2b7a0a": "af49696ed7d297d049c99571",
    "6914beaa4f2cae8220a4b369": "099d39674fc0ff2a71c156e6",
    "69ea2651eab4282a7ad3b61d": "068eaa03ea4813bae671c7c8",
    "6ab917880141fd24b84421e9": "7add2f8f207c8e5b48273c3a",
    "6c5c67fa7cb483a3e7aae344": "2cb996bde8f88085707fd494",
    "6f826e8fff06bb43e5ba7634": "ceafa5b8dad46d88f23bfdff",
    "747c82d415912a59f0f3e47b": "3a28caa57ca9a5a38f908958",
    "7a0a8032bda47d020bbf6c03": "ecd5edb95516fe40553c9a81",
    "7b4c089bd5e479868a302a27": "a5fa71704fe8682076987ce9",
    "7d793ef95b5f150a99fa062d": "51b7dd9697517c8e0aad7b9e",
    "7f79cdc60d6ff2c03eb6c9fc": "b7920423728c8cf137d9adcb",
    "94878106f45a9360a6f6b044": "d1cec6becc0adcef8021b52c",
    "95092a359d2c77a163da2aaa": "01c23fff7631a8c76ef22562",
    "9e12eb53b42b6a4fe862b708": "668d89e7de2ef458bb7859d6",
    "acfbe0781426c38754a15c37": "3c24e376c698e34e935fd6a1",
    "b6ee7d7c6be0df1b19a2df80": "fe904b231d265d34d63ae3aa",
    "c880dc0530c8a80ecbc9c44d": "ec6ee0475668a024bc9f0fa7",
    "cd3ef421888761fe2df3da0d": "df9184f8130956ef37745228",
    "d1c6589b7e87c1973cdad834": "1d13c1dd0bfae4a118a777f6",
    "d5f5a78b38de0408c37b7f66": "26d4dd7f4082e12387927143",
    "dfcf9732edcabd136f48bd38": "ee243e31d8fe6482d887ba67",
    "eea292949184aa69aa498c3c": "c6552de9d284794d8865cab4",
    "f1a2c86a3d6ff285ffe0fdf1": "d5b1bedaf00a62a39f2c3a33",
    "fb3dfadf2986c049d860d354": "939f5def48813a82831cce30",
    "ff6ca917ff0da29c9aa0d9ef": "a46810c6d8405b3b3bdddebf"
}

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
    "X": {"title_present": bool, "page_numbers_present": bool},
    "Y": {"sections_present": list},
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


def validate_case(case):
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
    elif check == "X":
        passed = facts["title_present"] and facts["page_numbers_present"]
    elif check == "Y":
        passed = {"services", "contact"} <= set(facts["sections_present"])
    else:
        raise ValueError("unknown check")
    return "consistent" if passed else FAILURE_CODES[check]


class Session:
    """One isolated episode. step()/initial() return learner-visible messages only.

    training=True exposes process rewards. Test messages hide all scoring,
    including final correctness. evaluation() is an author-only backend API.
    No trajectory is generated, saved, or exported by this class.
    """

    def __init__(self, case, *, training=False, budget=BUDGET):
        validate_case(case)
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
        payload = {"application_id": app["application_id"], "material_handle": handle, "check_id": check, "facts": facts}
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")).hexdigest()
        result = {
            "ok": True, "check_id": check, "material_handle": handle,
            "evidence_id": "EV-" + ENGLISH_EVIDENCE_ALIASES.get(digest[:24], digest[:24]), "facts": copy.deepcopy(facts),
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
