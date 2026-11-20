"""English hotel-booking benchmark, HT01–HT12."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public" / "en"
COMPANIES = tuple(f"HT{i:02}" for i in range(1, 13))
CASES = tuple(f"Q{i:02}" for i in range(1, 13))
SYSTEM = 'Choose one hotel for the current trip. Return only {"hotel":"one exact hotel name from the options"}.'
FEEDBACK = ("Each historical trip has one submitted hotel and terminal correctness feedback. "
            "Positive feedback confirms that hotel for that trip. Negative feedback excludes only the submitted hotel.")


def questions(company):
    if company not in COMPANIES:
        raise ValueError(f"Unknown company: {company}")
    path = PUBLIC / company / "test12.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def messages(question, company=None, condition="direct", *, skill=None):
    prompt = {field: question[field] for field in ("task", "trip", "options")}
    system = SYSTEM
    if skill is not None and condition != "skill":
        raise ValueError("Only the skill condition accepts a skill.")
    if condition in ("given_rules", "direct20"):
        if company not in COMPANIES:
            raise ValueError("Supply a company for its historical context.")
        reference = json.loads((ROOT / "historical_references.json").read_bytes())[company]
        if condition == "given_rules":
            system += "\n\n<company_policy>\n" + reference["rules"] + "\n</company_policy>"
        else:
            history = "\n".join(json.dumps(row) for row in reference["history"])
            system += "\n\n<training_history>\n" + FEEDBACK + "\n" + history + "\n</training_history>"
    elif condition == "skill" and isinstance(skill, str) and skill.strip():
        system += "\n\n<skill>\n" + skill + "\n</skill>"
    elif condition != "direct":
        raise ValueError("Expected direct, given_rules, direct20 or a nonempty skill.")
    return [
        {"role": "system", "content": system},
        {"role": "user", "content": json.dumps(prompt, ensure_ascii=False)},
    ]


def score(company, question, response):
    try:
        choice = json.loads(response)
    except ValueError:
        choice = None
    valid = isinstance(choice, dict) and set(choice) == {"hotel"} and choice["hotel"] in question["options"]
    if not valid:
        return {"valid": False, "task_success": False}
    key = (ROOT / "author" / "answer_key.jsonl").read_text(encoding="utf-8")
    for line in key.splitlines():
        row = json.loads(line)
        if row["company"] == company and row["id"] == question["id"]:
            return {"valid": True, "task_success": choice["hotel"] == row["hotel_en"]}
    raise ValueError(f"Missing answer for {company}/{question['id']}")
