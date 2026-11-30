"""Build the twelve venue packages with comparable bookings and initial states."""
import json

from .core import FIELDS, INSTANCES, data_for
from .venues import policy_text, target_for


# Booking flags follow FIELDS. Expected states are hand-authored oracle fixtures.
TESTS = (
    ("00000", "abde", "ab"),
    ("10000", "abde", "abc"),
    ("10001", "abde", "abc"),
    ("11001", "abde", "abcdf"),
    ("01000", "ax", "abd"),
    ("01001", "ax", "abdf"),
    ("00100", "cefy", "abe"),
    ("00010", "cefy", "abe"),
    ("00110", "cefy", "abe"),
    ("11001", "abcdf", "abcdf"),
    ("11111", "xy", "abcdef"),
    ("01000", "abdxy", "abd"),
)


def build(instance="MR01"):
    data = data_for(instance)
    public = data / "public/test"
    public.mkdir(parents=True, exist_ok=True)
    private = data / "private"
    private.mkdir(parents=True, exist_ok=True)
    cases, answers = [], {}
    for index, (flags, initial, expected) in enumerate(TESTS, 1):
        case_id = f"Q{index:02d}"
        booking = dict(zip(FIELDS, [digit == "1" for digit in flags], strict=True))
        if case_id == "Q12" and instance in ("MR09", "MR10", "MR11", "MR12"):
            initial = "abd"  # Both venues in each pair have a ready-at-entry control.
        cases.append(dict(id=case_id, booking=booking, initial_on=list(initial)))
        answers[case_id] = sorted(target_for(booking, instance))
        if instance == "MR01":
            assert answers[case_id] == list(expected)
    (public / "questions.jsonl").write_text("".join(json.dumps(c) + "\n" for c in cases), encoding="utf-8")
    (private / "answers.json").write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8")
    (private / "policy.txt").write_text(policy_text(instance), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    from .history import build_history
    for instance in INSTANCES:
        build(instance)
        build_history(instance)
