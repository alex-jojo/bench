"""Build MR v2 with the same twelve distinct test bookings at every venue."""
import json

from .core import FIELDS, INSTANCES, data_for
from .venues import policy_text, target_for


# Flags follow FIELDS. Independently specified MR01 targets guard the policy code.
# Q10 and Q12 replace v1's duplicate bookings at Q04 and Q05.
TESTS = (
    ("00000", "ab"), ("10000", "abc"), ("10001", "abc"), ("11001", "abcdf"),
    ("01000", "abd"), ("01001", "abdf"), ("00100", "abe"), ("00010", "abe"),
    ("00110", "abe"), ("01111", "abdef"), ("11111", "abcdef"), ("10111", "abce"),
)


def build(instance="MR01"):
    data = data_for(instance)
    public = data / "public/test"
    public.mkdir(parents=True, exist_ok=True)
    private = data / "private"
    private.mkdir(parents=True, exist_ok=True)
    cases, answers = [], {}
    for index, (flags, expected) in enumerate(TESTS, 1):
        case_id = f"Q{index:02d}"
        booking = dict(zip(FIELDS, (digit == "1" for digit in flags), strict=True))
        cases.append(dict(id=case_id, booking=booking, initial_on=[]))
        answers[case_id] = sorted(target_for(booking, instance))
        if instance == "MR01":
            assert answers[case_id] == list(expected)
    (public / "questions.jsonl").write_text("".join(json.dumps(c) + "\n" for c in cases),
                                            encoding="utf-8", newline="\n")
    (private / "answers.json").write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8", newline="\n")
    (private / "policy.txt").write_text(policy_text(instance), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    from .history import build_history
    for instance in INSTANCES:
        build(instance)
        build_history(instance)
