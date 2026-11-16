"""Exact-board scoring shared by early P01 and every configured instance."""
import json
from copy import deepcopy
from collections import defaultdict
from .dataset import PuzzleDataset
from .session import read_questions, validate_prediction


def grade_submission(data, case, prediction, *, instance=None):
    """Author-side grade of a completed attempt; never returned by the session."""
    answer = PuzzleDataset(data, instance=instance).answers()[case]
    return {'success': bool(prediction and prediction['next_state'] == answer['next_state']),
            'prediction': deepcopy(prediction), 'expected': answer['next_state'],
            'transition': answer['diagnostics'].get('transition'),
            'glyph': answer['diagnostics']['glyph'],
            'termination_reason': 'submitted' if prediction else 'invalid_or_missing_submission'}


def score(data, predictions, source="provided_predictions", *, instance=None):
    data = PuzzleDataset(data, instance=instance).root
    questions = read_questions(data)
    gold = json.loads((data / "private/answers.json").read_text(encoding="utf-8"))
    ids = {q["id"] for q in questions}
    rows = {}
    for row in predictions:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or row["id"] not in ids:
            raise ValueError("prediction must identify a known test case")
        if row["id"] in rows:
            raise ValueError("duplicate prediction ID: " + row["id"])
        rows[row["id"]] = row
    groups = defaultdict(lambda: [0, 0])
    details = []
    correct = missing = invalid = submitted = correct_cells = 0
    for q in questions:
        ident = q["id"]
        answer = gold[ident]
        row = rows.get(ident)
        predicted = None
        error = None
        if row is None:
            missing += 1
            status = "missing"
        else:
            try:
                if set(row) - {"id", "next_state", "reason"}:
                    raise ValueError("unexpected prediction fields")
                predicted = validate_prediction({k: v for k, v in row.items() if k != "id"})["next_state"]
                submitted += 1
                status = "submitted"
            except ValueError as exc:
                error = str(exc)
                invalid += 1
                status = "invalid"
        ok = predicted == answer["next_state"]
        correct += int(ok)
        if predicted is not None:
            correct_cells += sum(a == b for a, b in zip(predicted, answer["next_state"]))
        meta = answer["diagnostics"]
        keys = ["all", "glyph/" + meta["glyph"], "source_before/" + str(meta["source_before"]),
                "glyph_source/" + meta["glyph"] + "/" + str(meta["source_before"]), "scope/" + meta["scope"]]
        if "transition" in meta:
            keys.extend(("transition/" + meta["transition"], "glyph_transition/" + meta["glyph"] + "/" + meta["transition"]))
        for key in keys:
            groups[key][0] += int(ok)
            groups[key][1] += 1
        details.append({"id": ident, "status": status, "predicted": predicted, "gold": answer["next_state"],
                        "correct": ok, "format_error": error})
    total = len(questions)
    return {
        "source": source, "primary_metric": "exact_next_board_accuracy", "total": total,
        "correct": correct, "accuracy": correct / total, "valid_submissions": submitted,
        "missing_predictions": missing, "invalid_predictions": invalid,
        "cell_accuracy_diagnostic_only": correct_cells / (total * 9),
        "groups": {k: {"correct": v[0], "total": v[1], "accuracy": v[0] / v[1]} for k, v in sorted(groups.items())},
        "cases": details,
    }
