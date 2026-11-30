"""Single-order checkout sessions backed by the OD dataset."""

from __future__ import annotations

import hashlib
import json
from copy import deepcopy
from math import isfinite
from pathlib import Path
from skill_experiments.bool_protocol import historical_submission, skill_outcome, skill_trajectory
from .legacy import as_english
from .public_structure import PUBLIC_STRUCTURE


DATA_DIR = Path(__file__).resolve().parent / "data"
if DATA_DIR.is_file() and DATA_DIR.read_text(encoding="utf-8").strip() == "../../../../storage/balanced_mail_order_en_v1/order":
    DATA_DIR = Path(__file__).resolve().parents[4] / "storage/balanced_mail_order_en_v1/order"
LABELS = ("Double points", "CNY 20 off", "Free shipping", "No promotion")
CONDITIONS = ("direct", "direct20", "given_rules")
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
SYSTEM = "Choose one of the order's options. Return only the exact text of the selected option."


def _read_json(path):
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def _read_rows(path):
    with path.open(encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                yield json.loads(line)


def training_trajectories(folder):
    """Load the verified 20 one-step checkout histories, including older replay files."""
    data = (folder / "trajectories.jsonl").read_bytes()
    receipt = _read_json(folder / "LABEL_CONTRACT.json")
    if hashlib.sha256(data).hexdigest() != receipt["trajectory_sha256"]:
        raise ValueError(f"Training trajectory checksum mismatch in {folder}")
    rows = [skill_trajectory("OD", json.loads(line)) for line in data.splitlines()]
    if [row["id"] for row in rows] != [f"H{i:02d}" for i in range(1, 21)] or sum(map(skill_outcome, rows)) != 10:
        raise ValueError(f"Expected 20 ordered checkout trajectories with balanced feedback in {folder}")
    return rows


def public_submission(row, options):
    order, label, correct = historical_submission("OD", row, options)
    return {"order": order, "submitted": label, "label_correct": correct}


def list_instances(data_dir=None):
    """Return the store IDs published in the suite."""
    root = DATA_DIR if data_dir is None else Path(data_dir)
    return _read_json(root / "suite.json")["instances"]


def _choice(order, key, choices):
    value = order[key]
    if value not in choices:
        raise ValueError(f"invalid order field {key}: {value!r}")
    return value


def order_bits(order):
    """Decode the six customer-visible facts in a, b, c, d, e, f order."""
    if "prior_completed_orders" not in order:
        order = as_english(order)
    previous = order["prior_completed_orders"]
    subtotal = order["merchandise_subtotal_cny_before_discounts_excluding_shipping"]
    if type(previous) is not int or previous < 0:
        raise ValueError("prior_completed_orders must be a non-negative integer")
    if type(subtotal) not in (int, float) or subtotal < 0 or (type(subtotal) is float and not isfinite(subtotal)):
        raise ValueError("merchandise subtotal must be a finite non-negative number")

    member = _choice(order, "membership_status", ("Regular customer", "Member"))
    channel = _choice(order, "order_channel", ("App", "Website"))
    brands = _choice(order, "product_brands", ("Includes a store-brand item", "Third-party brands only"))
    weekday = _choice(order, "order_day", WEEKDAYS)
    facts = (previous == 0, member == "Member", channel == "App", subtotal >= 200,
             brands == "Includes a store-brand item", weekday in ("Saturday", "Sunday"))
    return "".join("1" if fact else "0" for fact in facts)


def classify_order(order, policy):
    """Evaluate the ordered conditions against the order itself."""
    facts = dict(zip("abcdef", order_bits(order)))
    for rule in policy["rules"]:
        terms = rule["condition"].split("|")
        if any(all(facts[factor] == "1" for factor in term) for term in terms):
            return rule["label"]
    return policy["default"]


class OrderEnvironment:
    """One store, one test order, and one submission per session."""

    def __init__(self, instance, case, condition="direct", *, data_dir=None):
        if condition not in CONDITIONS:
            raise ValueError(f"unknown condition: {condition}")
        root = DATA_DIR if data_dir is None else Path(data_dir)
        suite = _read_json(root / "suite.json")
        if instance not in suite["instances"]:
            raise ValueError(f"unknown store: {instance}")
        self._legacy = suite.get("version") == "order_checkout_v1"
        self.balanced = suite.get("version") == "order_checkout_balanced_en_v1"
        self._condition = condition
        self._store = root / "instances" / instance
        public = self._store / "public"
        question = next((row for row in _read_rows(public / "test12.jsonl") if row["id"] == case), None)
        if question is None:
            raise ValueError(f"unknown test order in {instance}: {case}")
        self._question = {key: question[key] for key in ("task", "order", "options")}
        if condition == "direct20":
            self._question["history"] = [public_submission(row, self._question["options"])
                                         for row in _read_rows(public / "training20.jsonl")]
            self._question["history_instructions"] = (
                "These are previous, independent orders from this store. The submitted field records "
                "the option selected for that order. A true label_correct confirms that selection. "
                "A false label_correct only rules out the selected option for that order."
            )
        elif condition == "given_rules":
            policy = _read_json(self._store / "author" / "policy.json")
            self._question["rules"] = {
                "factors": suite["factors"],
                "rules": policy["rules"],
                "default": policy["default"],
                "instructions": "Adjacent letters mean all listed conditions must hold. A vertical bar separates "
                                "alternatives. Apply the rules in the order shown. The first matching rule "
                                "determines the promotion. Use the default if no rule matches.",
            }
        if self._legacy:
            self._question = as_english(self._question)
        self.terminal = False

    def observation(self):
        """Return a fresh copy of this case's allowed model input."""
        if self.terminal:
            raise RuntimeError("this order session has ended")
        return deepcopy(self._question)

    def messages(self):
        """Return the complete English input for one independent model call."""
        if self.balanced:
            from .run_mail_style import baseline_messages
            return baseline_messages(self, self._condition, self._store.name, self._store.parents[1])
        return [
            {"role": "system", "content": SYSTEM + "\n\n" + PUBLIC_STRUCTURE},
            {"role": "user", "content": json.dumps(self.observation(), ensure_ascii=False, separators=(",", ":"))},
        ]

    def submit(self, label):
        """Consume the one submission and return correctness-only feedback."""
        if self.terminal:
            raise RuntimeError("this order session has ended")
        self.terminal = True
        if self._legacy:
            label = as_english(label)
        if label not in self._question["options"]:
            raise ValueError("submission must be one of the four offered labels")
        policy = _read_json(self._store / "author" / "policy.json")
        if self._legacy:
            policy = as_english(policy)
        correct = label == classify_order(self._question["order"], policy)
        return {"label_correct": correct, "task_success": correct, "terminal": True}
