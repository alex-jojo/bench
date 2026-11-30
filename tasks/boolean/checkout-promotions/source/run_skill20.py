"""Build checkout induction messages from public histories."""

if __name__ == "__main__":
    raise SystemExit("This evaluator is archived. Use python -m skill_experiments eval FAMILY INSTANCE METHOD --out DIR.")

from skill_experiments import bool_protocol
from skill_experiments.bool_protocol import skill_trajectory


def induction_messages(rows):
    records = [skill_trajectory("OD", row) if "synthetic" in row else row for row in rows]
    return bool_protocol.induction_messages("OD", records)
