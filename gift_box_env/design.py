"""Frozen author specifications for the six paired store comparisons."""
from copy import deepcopy


BIRTHDAY = {"birthday": True}
MEMBER_BIRTHDAY = {"birthday": True, "member": True}
WRAPPED_BIRTHDAY = {"birthday": True, "gift_wrap": True}
RETURNING_BIRTHDAY = {"birthday": True, "first_order": False}
FIRST_ORDER = {"first_order": True}
MEMBER = {"member": True}
FIRST_MEMBER = {"member": True, "first_order": True}
RETURNING_MEMBER = {"member": True, "first_order": False}
MEMBER_OR_FIRST = [MEMBER, FIRST_ORDER]
WRAPPED = {"gift_wrap": True}
WRAPPED_PICKUP = {"gift_wrap": True, "courier": False}
WRAPPED_MEMBER = {"gift_wrap": True, "member": True}
WRAPPED_OR_BIRTHDAY = [WRAPPED, BIRTHDAY]
COURIER = {"courier": True}
WRAPPED_COURIER = {"courier": True, "gift_wrap": True}
PLAIN_COURIER = {"courier": True, "gift_wrap": False}
COURIER_OR_WRAPPED = [COURIER, WRAPPED]

# Each row lists the conditions for card, sample, ribbon and extra cushioning.
STORES = {
    "GB01": (BIRTHDAY, FIRST_MEMBER, WRAPPED, COURIER),
    "GB02": (MEMBER_BIRTHDAY, FIRST_MEMBER, WRAPPED, COURIER),
    "GB03": (WRAPPED_BIRTHDAY, MEMBER_OR_FIRST, WRAPPED_PICKUP, WRAPPED_COURIER),
    "GB04": (WRAPPED_BIRTHDAY, FIRST_MEMBER, WRAPPED_PICKUP, WRAPPED_COURIER),
    "GB05": (BIRTHDAY, FIRST_ORDER, WRAPPED_OR_BIRTHDAY, WRAPPED_COURIER),
    "GB06": (RETURNING_BIRTHDAY, FIRST_ORDER, WRAPPED_OR_BIRTHDAY, WRAPPED_COURIER),
    "GB07": (MEMBER_BIRTHDAY, RETURNING_MEMBER, WRAPPED, COURIER),
    "GB08": (MEMBER_BIRTHDAY, RETURNING_MEMBER, WRAPPED_PICKUP, COURIER),
    "GB09": (WRAPPED_BIRTHDAY, MEMBER, WRAPPED_MEMBER, COURIER),
    "GB10": (WRAPPED_BIRTHDAY, MEMBER, WRAPPED_MEMBER, COURIER_OR_WRAPPED),
    "GB11": (RETURNING_BIRTHDAY, MEMBER_OR_FIRST, WRAPPED, PLAIN_COURIER),
    "GB12": (RETURNING_BIRTHDAY, MEMBER_OR_FIRST, WRAPPED_PICKUP, COURIER),
}

# Profile numbers encode the five public attributes in core.FIELDS order.
PAIR_TESTS = {
    ("GB01", "GB02"): (4, 5, 7, 6, 0, 10, 24, 1, 31, 19, 26, 8),
    ("GB03", "GB04"): (0, 5, 7, 4, 8, 10, 11, 18, 31, 19, 26, 20),
    ("GB05", "GB06"): (0, 5, 7, 4, 8, 10, 11, 13, 31, 19, 26, 21),
    ("GB07", "GB08"): (0, 5, 7, 3, 8, 10, 24, 28, 31, 19, 26, 29),
    ("GB09", "GB10"): (0, 5, 7, 8, 11, 10, 13, 18, 31, 19, 26, 20),
    ("GB11", "GB12"): (0, 5, 7, 3, 8, 10, 24, 28, 31, 19, 26, 29),
}
ANCHORS = ("Q02", "Q03", "Q06", "Q09", "Q10", "Q11")


def policy_for(store):
    return {"a": {}, "b": {}, **deepcopy(dict(zip("cdef", STORES[store]))), "x": None, "y": None}


def test_profiles(store):
    return next(profiles for pair, profiles in PAIR_TESTS.items() if store in pair)
