"""English hotel-booking benchmark, HT01–HT12."""

import json
from pathlib import Path

from skill_experiments import bool_protocol


ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public" / "en"
COMPANIES = tuple(f"HT{i:02}" for i in range(1, 13))
CASES = tuple(f"Q{i:02}" for i in range(1, 13))


def questions(company):
    if company not in COMPANIES:
        raise ValueError(f"Unknown company: {company}")
    path = PUBLIC / company / "test12.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def messages(question, company=None, condition="direct", *, skill=None):
    prompt = {field: question[field] for field in ("task", "trip", "options")}
    if skill is not None and condition != "skill":
        raise ValueError("Only the skill condition accepts a skill.")
    if condition in ("given_rules", "direct20"):
        if company not in COMPANIES:
            raise ValueError("Supply a company for its reference context.")
        if condition == "given_rules":
            policies = json.loads((ROOT / "author/policy_design.json").read_bytes())["companies"]
            policy = next(row for row in policies if row["company"] == company)
            rules = [(row["when"].replace("&", "AND").replace("|", "OR"), row["hotel"]) for row in policy["priority"]]
            return bool_protocol.messages("HT", prompt, "rules", bool_protocol.policy_text(rules, policy["default_hotel"]))
        reference = json.loads((ROOT / "historical_references.json").read_bytes())[company]
        return bool_protocol.messages("HT", prompt, "experiences", reference["history"])
    if condition == "skill" and isinstance(skill, str) and skill.strip():
        return bool_protocol.messages("HT", prompt, "skill", skill)
    if condition != "direct":
        raise ValueError("Expected direct, given_rules, direct20 or a nonempty skill.")
    return bool_protocol.messages("HT", prompt)


def score(company, question, response):
    label = bool_protocol.parse_label(response, question["options"])
    if label is None:
        return {"valid": False, "task_success": False}
    key = (ROOT / "author" / "answer_key.jsonl").read_text(encoding="utf-8")
    for line in key.splitlines():
        row = json.loads(line)
        if row["company"] == company and row["id"] == question["id"]:
            return {"valid": True, "task_success": label == row["hotel_en"]}
    raise ValueError(f"Missing answer for {company}/{question['id']}")
