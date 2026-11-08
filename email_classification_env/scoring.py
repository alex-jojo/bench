"""Offline priority scoring shared by single-mail and multi-instance datasets."""
if __package__:
    from .policy import LABELS
else:
    from policy import LABELS

def score(payload, expected):
    if not isinstance(payload, dict) or set(payload) != {"items"} or not isinstance(payload["items"], list):
        raise ValueError('expected {"items":[{"email_id":"M001","priority":"P0"}]}')
    predictions = {}
    for item in payload["items"]:
        if not isinstance(item, dict) or set(item) - {"email_id", "priority", "reason"}:
            raise ValueError("invalid prediction fields")
        mid, label = item.get("email_id"), item.get("priority")
        if not isinstance(mid, str) or mid not in expected:
            raise ValueError(f"unknown email id: {mid!r}")
        if mid in predictions:
            raise ValueError(f"duplicate email id: {mid}")
        if label not in LABELS or not isinstance(item.get("reason", ""), str):
            raise ValueError("invalid priority or reason")
        predictions[mid] = label
    matrix = {p: {q: 0 for q in (*LABELS, "MISSING")} for p in LABELS}
    errors = []
    for mid, truth in expected.items():
        got = predictions.get(mid, "MISSING")
        matrix[truth][got] += 1
        if got != truth:
            errors.append({"email_id": mid, "expected": truth, "predicted": got})
    per_class = {}
    for p in LABELS:
        tp, support, called = matrix[p][p], sum(matrix[p].values()), sum(matrix[q][p] for q in LABELS)
        precision, recall = (tp / called if called else 0), (tp / support if support else 0)
        per_class[p] = {"support": support, "precision": precision, "recall": recall,
                        "f1": 2 * precision * recall / (precision + recall) if precision + recall else 0}
    present = [p for p in LABELS if per_class[p]["support"]]
    total, correct = len(expected), len(expected) - len(errors)
    return {"total": total, "submitted": len(predictions), "missing": total - len(predictions),
            "correct": correct, "accuracy": correct / total,
            "macro_f1": sum(per_class[p]["f1"] for p in present) / len(present),
            "balanced_accuracy": sum(per_class[p]["recall"] for p in present) / len(present),
            "macro_labels": present, "per_class": per_class, "confusion_matrix": matrix,
            "errors": errors, "reason_scored": False}
