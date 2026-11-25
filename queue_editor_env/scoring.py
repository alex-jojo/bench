"""Exact-queue grading for an instance's held-out questions."""
import json

from .public import BRANCHES, KEYS, branch, instance_path, load_public, strict_json, valid_submission


def score(lines, instance):
    questions = {q["id"]: q for q in load_public(instance, "questions.json")}
    answers = json.loads((instance_path(instance) / "private/answers.json").read_text(encoding="utf-8"))
    predictions = {}
    for line in lines:
        if not line.strip():
            continue
        row = strict_json(line)
        if not isinstance(row, dict):
            raise ValueError("Expected an object with a question id")
        ident = row.pop("id", None)
        if not isinstance(ident, str) or ident not in questions or ident in predictions:
            raise ValueError(f"Missing, unknown or duplicate question id: {ident}")
        predictions[ident] = row["next_state"] if valid_submission(row, questions[ident]["before"]) else None
    by_branch = {key: {case: {"correct": 0, "total": 0} for case in BRANCHES} for key in KEYS}
    correct = 0
    for ident, q in questions.items():
        hit = int(predictions.get(ident) == answers[ident])
        correct += hit
        group = by_branch[q["action"]][branch(q["before"], q["action"], instance)]
        group["correct"] += hit
        group["total"] += 1
    return {"correct": correct, "total": len(questions), "accuracy": correct / len(questions),
            "missing": len(questions) - len(predictions), "invalid": sum(p is None for p in predictions.values()),
            "by_branch": by_branch}
