"""Observable policy constraints derived from public EASE training episodes."""
from dataclasses import dataclass
import re

from skill_experiments import bool_protocol


def hotel_bits(trip):
    def pick(pattern):
        hits = re.findall(pattern, trip, re.I)
        if len(hits) != 1:
            raise ValueError(f"Ambiguous public itinerary field: {pattern}")
        return hits[0]

    meeting = pick(r"first meeting[^.]*?(\d\d:\d\d)")
    arrival, day = pick(r"(?:hotel arrival|arrival at the hotel|reach the hotel)[^.]*?(\d\d:\d\d) on the (scheduled check-in date|day after the scheduled check-in date)")
    nights = pick(r"\b(one|two|three|four|five|\d+)(?: consecutive)? nights?\b")
    numbers = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
    transport = pick(r"\b(train|coach|car|flies|flight)\b")
    visit = pick(r"(first visit|for the first time|visited the city before)")
    party = pick(r"(two travelers|[2-9] travelers|with one colleague|traveling alone|only the lead guest)")
    return (meeting < "09:00", transport == "train", (int(nights) if nights.isdigit() else numbers[nights]) >= 3,
            day.startswith("day after") or arrival >= "22:00", visit != "visited the city before",
            party.lower() not in ("traveling alone", "only the lead guest"))


def boolean_facts(prefix, row):
    value = row["initial_observation"][bool_protocol.INPUT_FIELDS[prefix]]
    if prefix == "MX":
        from email_classification_env.build_mixed_mail_core12 import features
        return {key: bool(bit) for key, bit in features(row).items()}
    if prefix == "OD":
        from order_checkout_env.environment import order_bits
        bits = [x == "1" for x in order_bits(value)]
    elif prefix == "CO":
        parts = value.split("/")
        directories = parts[:-1]
        bits = (directories[:3] in (["sdk", "src", "payments"], ["sdk", "tests", "payments"]),
                directories[:2] == ["sdk", "tests"], "generated" in directories, "v2" in directories,
                "models" in directories, parts[-1].endswith(".py"))
    else:
        bits = hotel_bits(value)
    return dict(zip("abcdef", bits))


@dataclass(frozen=True)
class Constraint:
    source: str
    item: str | None
    value: object
    equal: bool

    def check(self, prediction):
        if isinstance(prediction, dict) and self.item is None:
            expected = self.value
            if any(state is not None and state != (key in expected) for key, state in prediction.items()):
                return not self.equal
            if None in prediction.values():
                return None
            return self.equal
        result = prediction[self.item] if isinstance(prediction, dict) else prediction
        return None if result is None else (result == self.value) == self.equal

    def record(self):
        return {"source": self.source, "item": self.item,
                "value": sorted(self.value) if isinstance(self.value, frozenset) else self.value,
                "equal": self.equal}


def report_selection(report, receipts):
    """A failed report can rule out its exact set only when its other requirements hold."""
    if not isinstance(report, dict) or set(report) != {"checks", "decision"} or not isinstance(report["checks"], list):
        return None
    ids = []
    for entry in report["checks"]:
        if not isinstance(entry, dict) or set(entry) != {"check_id", "finding", "evidence_id"}:
            return None
        key = entry["check_id"]
        if not isinstance(key, str) or key not in receipts or key in ids:
            return None
        if any(entry[k] != receipts[key][k] for k in ("finding", "evidence_id")):
            return None
        ids.append(key)
    decision = "approve" if all(receipts[k]["finding"] == "consistent" for k in ids) else "request_changes"
    return ids if report["decision"] == decision else None


def selection_constraints(prefix, row):
    seen = set()
    receipts = {}
    constraints = []
    final_set = None
    success = row["outcome"]["task_success"] if "outcome" in row else row["task_success"]
    for number, step in enumerate(row["steps"], 1):
        action, outer = step["action"], step["observation"]
        event = outer["observation"] if prefix == "PR" else outer
        if not event["ok"]:
            continue
        tool, args = action["tool"], action["arguments"]
        source = f"step/{number}"
        reward = outer["reward"]
        if reward not in (0, 1):
            raise ValueError("Expected a binary public step reward")
        if tool == "pack":
            key = args["item"]
            if key not in seen:
                constraints.append(Constraint(source, key, bool(reward), True))
            seen.add(key)
        elif tool == "inspect":
            key = args["check_id"]
            if key not in receipts:
                constraints.append(Constraint(source, key, bool(reward), True))
            receipts[key] = event
        elif tool == "write_section":
            key = args["section"]
            reference = row["work_order"]["reference"]
            fields = args["fields"]
            if key not in seen and all(reference[k] == v for k, v in fields.items()):
                constraints.append(Constraint(source, key, bool(reward), True))
            seen.add(key)
        elif tool == "set_device":
            key, on = args["device"], args["on"]
            if key not in seen and on != (key in row["initial_on"]):
                constraints.append(Constraint(source, key, on if reward else not on, True))
                seen.add(key)
        elif tool == "seal":
            final_set = event["box"]
        elif tool == "ready":
            final_set = event["on"]
        elif tool == "submit_report":
            final_set = report_selection(args["report"], receipts)
        elif tool == "submit":
            draft = event["draft"]
            reference = row["work_order"]["reference"]
            if all(reference[k] == v for section in draft for k, v in section["fields"].items()):
                final_set = [s["section"] for s in draft]
    if final_set is not None and len(set(final_set)) == len(final_set):
        constraints.append(Constraint("outcome", None, frozenset(final_set), success))
    elif success:
        raise ValueError("Successful public episode lacks a valid terminal selection")
    return constraints


def selection_catalog(prefix, row):
    if prefix == "GB":
        return tuple(row["initial"]["shelf"])
    if prefix == "PR":
        return tuple(row["initial"]["application"]["material_handles"])
    if prefix == "MR":
        from meeting_room_env.core import DEVICES
        return tuple(DEVICES)
    from onboarding_letter_env.core import CATALOG
    return tuple(CATALOG)


def visible_ids(prefix, row, catalog):
    if prefix in ("GB", "PR"):
        return set(catalog)
    visible = set(row.get("initial_on", []))
    for step in row["steps"]:
        event = step["observation"]
        visible.update(event.get("on", []))
        visible.update(part["section"] for part in event.get("draft", []))
    return visible.intersection(catalog)


def public_case(inputs, row):
    if inputs.family == "boolean":
        confirmed = bool_protocol.skill_outcome(row)
        step, = row["steps"]
        return (boolean_facts(inputs.prefix, row), tuple(row["initial_observation"]["options"]),
                [Constraint("step/1", None, step["action"]["label"], confirmed)])
    from multi_select import profile_for_record
    return (profile_for_record(inputs.prefix, row), selection_catalog(inputs.prefix, row),
            selection_constraints(inputs.prefix, row))
