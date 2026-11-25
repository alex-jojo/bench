"""Offline exact-match scoring for one-step test predictions."""
import json

from .public import PAIRS, comparison, instance_dir, load_public, strict_json, valid_submission


def score(lines, instance="TK01"):
    questions = load_public("questions.json", instance)
    gold = json.loads((instance_dir(instance) / "private" / "answers.json").read_text(encoding="utf-8"))
    predictions = {}
    for line in lines:
        if not line.strip():
            continue
        row = strict_json(line)
        if not isinstance(row, dict):
            raise ValueError("Expected a prediction object with a question id")
        case = row.pop("id", None)
        if not isinstance(case, str) or case not in gold or case in predictions:
            raise ValueError(f"Missing, unknown or duplicate question id: {case}")
        predictions[case] = row["next_state"] if valid_submission(row) else None

    by_branch = {v: {b: {"correct": 0, "total": 0} for b in ("HIGH", "EQUAL", "LOW")}
                 for v in PAIRS}
    correct = 0
    for q in questions:
        case, valve = q["id"], q["action"]
        hit = int(predictions.get(case) == gold[case])
        stats = by_branch[valve][comparison(q["before"], valve)]
        stats["correct"] += hit
        stats["total"] += 1
        correct += hit
    return {"correct": correct, "total": len(questions),
            "accuracy": correct / len(questions), "by_branch": by_branch}
