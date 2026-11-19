"""English hotel-booking benchmark, HT01–HT12."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
PUBLIC = ROOT / "public" / "en"
COMPANIES = tuple(f"HT{i:02}" for i in range(1, 13))
CASES = tuple(f"Q{i:02}" for i in range(1, 13))


def questions(company):
    if company not in COMPANIES:
        raise ValueError(f"Unknown company: {company}")
    path = PUBLIC / company / "test12.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def messages(question):
    prompt = {field: question[field] for field in ("task", "trip", "options")}
    return [
        {"role": "system", "content": (PUBLIC / "system.txt").read_text(encoding="utf-8").strip()},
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
