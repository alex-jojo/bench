"""Information shared by every checkout condition, independent of the store."""

from skill_experiments.bool_protocol import public_rules
from skill_experiments.public_rules import with_public_rules


PUBLIC_STRUCTURE = public_rules("OD")


def with_public_structure(messages):
    return with_public_rules(messages, PUBLIC_STRUCTURE)
