"""Component releases, executable feature fixtures and the episode interface."""
import itertools
import json
from functools import lru_cache


# The directed edge names and release ranges are the author's private mechanism.
REQUIRES = {
    "Export": {1: {"PDF": [1]}, 2: {"PDF": [2, 3]}},
    "PDF": {1: {"Layout": [1]}, 2: {"Layout": [2]}, 3: {"Layout": [3]}},
    "Layout": {1: {"Text": [1]}, 2: {"Text": [2]}, 3: {"Text": [3]}},
    "Preview": {1: {"Screen": [1]}, 2: {"Screen": [2]}},
    "Screen": {1: {"Text": [1, 2]}, 2: {"Text": [2, 3]}},
    "Text": {1: {"Font": [1]}, 2: {"Font": [1]}, 3: {"Font": [2]}},
    "Font": {1: {"Glyph": [2]}, 2: {"Glyph": [3]}},
    "Print": {1: {"Raster": [1]}},
    "Raster": {1: {"Glyph": [2, 3]}},
    "Glyph": {2: {"Runtime": [1]}, 3: {"Runtime": [2]}},
    "Runtime": {1: {}, 2: {}},
}
PUBLIC_RELEASES = {k: sorted(v) for k, v in sorted(REQUIRES.items())}
FEATURES = ("Export", "Preview", "Print")
CALL_LIMIT = 3
FIXTURE = "Aa9"
EXPECTED = {"Export": "PDF[65 97 57]", "Preview": "Screen[65 97 57]", "Print": "Print[65 97 57]"}


def render(package, state, document, contracts=REQUIRES):
    requirements = contracts[package][state[package]]
    if package == "Runtime":
        return " ".join(str(ord(c)) for c in document)
    child, allowed = next(iter(requirements.items()))
    if state[child] not in allowed:
        raise ValueError("Incompatible component release")
    payload = render(child, state, document, contracts)
    formats = {"Export": "PDF", "Preview": "Screen", "Print": "Print"}
    return f"{formats[package]}[{payload}]" if package in formats else payload


def probe(state):
    checks = {}
    for name in FEATURES:
        try:
            checks[name] = render(name, state, FIXTURE) == EXPECTED[name]
        except ValueError:
            checks[name] = False
    return checks


@lru_cache(maxsize=1)
def feasible_states():
    plans = []
    for versions in itertools.product(*PUBLIC_RELEASES.values()):
        plan = dict(zip(PUBLIC_RELEASES, versions))
        if all(plan[child] in allowed for name, v in plan.items()
               for child, allowed in REQUIRES[name][v].items()):
            plans.append(plan)
    return plans


def rank(case, state):
    changed = sum(state[k] != v for k, v in case["installed"].items())
    if case["objective"] == "highest_pdf_then_fewest_changes":
        return (-state["PDF"], changed)
    return (changed,)


def permitted(case, state):
    return (all(state[k] == v for k, v in case["required"].items())
            and all(state[k] == case["installed"][k] for k in case["pinned"]))


def optimal(case):
    feasible = [p for p in feasible_states() if permitted(case, p)]
    best = min(rank(case, p) for p in feasible)
    return [p for p in feasible if rank(case, p) == best]


COMMON_INSTRUCTIONS = """Complete the work order on one shared installation. Start from starting_stock, including staged changes. Apply required_releases and keep pinned_releases fixed. Plan one installation in which Export, Preview and Print all work. Compatibility is fixed across orders.

When a compatibility table is supplied, start at each feature's proposed release and follow its dependencies recursively to the leaves. Check every path against the same candidate. Each dependency must use an explicitly listed release, even when a higher release is available. Shared components must satisfy every path that uses them. Without a table, use the available evidence to propose a candidate for all three features.

First find a feasible installation, then apply the order's objective. For highest_pdf_then_fewest_changes, maximize the PDF release among feasible installations, then minimize changes among those tied for the highest PDF. For fewest_changes, minimize changes directly. Count each component whose release differs from starting_stock once.

Copy the tool name and work_order_id exactly from the work order. Call check_upgrade first with the complete changes relative to starting_stock. Use available integer releases. Omitted components keep their starting releases. Each check tests a temporary copy and reports only feature pass/fail. Wait for the observation. If all three features pass, immediately call submit_upgrade with exactly the same changes.

If a feature fails and at least two calls remain, use the feature results to narrow the revision. Keep unaffected releases. If a shared component changes, retrace every feature that uses it before the next check. Send the complete revised changes to check_upgrade. Never check the same installation twice. Every attempted action costs one call. Reserve the final call for submission. If only one call remains without a passing check, the order ends unsubmitted."""

SYSTEM = COMMON_INSTRUCTIONS + (
    '\nReturn exactly one JSON object with a single top-level key, "action". '
    'Do not include Markdown, explanations, or text outside the JSON object.\n'
    '{"action":{"name":"<listed tool>","arguments":{"work_order_id":"<current ID>",'
    '"changes":{"<component>":<integer release>}}}}')

TOOLS = {
    "check_upgrade": {"description": "Test a proposed installation and report whether Export, Preview and Print each work."},
    "submit_upgrade": {"description": "Apply the proposed installation, submit it for acceptance and end the work order."},
}


def public_order(case):
    return {
        "work_order_id": case["work_order_id"],
        "title": "Typesetting workstation upgrade",
        "target": case["request"],
        "required_output": {
            "required_releases": case["required"],
            "pinned_releases": {name: case["installed"][name] for name in case["pinned"]},
            "working_features": list(FEATURES),
            "objective": case["objective"],
        },
        "starting_stock": case["installed"],
        "resources": {"available_releases": PUBLIC_RELEASES},
        "remaining_calls": CALL_LIMIT,
        "submission_tool": "submit_upgrade",
    }


def rule_card():
    return json.dumps({
        "scope": "These compatibility rules apply to every work order in this instance.",
        "compatibility": REQUIRES,
        "interpretation": "Look up a component and its installed release. Every listed dependency must have one of its accepted releases. An empty object means that release has no dependencies.",
        "acceptance": "All requested features must work on the same installation. Honor required and pinned releases and attain the work order's objective.",
    }, separators=(",", ":"))


def messages(case, condition, context=""):
    body = {**public_order(case), "tools": TOOLS}
    if condition == "given_rules":
        if context:
            raise ValueError("given_rules uses the author rule card")
        body["reference_context"] = {"kind": "rules", "content": rule_card()}
    elif condition == "skill" and context.strip():
        body["reference_context"] = {"kind": "skill", "content": context}
    elif condition != "direct" or context:
        raise ValueError("Invalid reference condition")
    return [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]


def distinct_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON key")
        result[key] = value
    return result


class Episode:
    def __init__(self, case):
        self.case = case
        self.remaining = CALL_LIMIT
        self.checked_changes = None
        self.done = False
        self.grade = {"success": False, "submitted": False, "reason": "budget_exhausted"}

    def step(self, response):
        if self.done:
            raise RuntimeError("Episode already ended")
        self.remaining -= 1
        try:
            obj = json.loads(response, object_pairs_hook=distinct_keys)
            if not isinstance(obj, dict) or set(obj) != {"action"}:
                raise ValueError("Expected one action object")
            action = obj["action"]
            if not isinstance(action, dict) or set(action) != {"name", "arguments"}:
                raise ValueError("Expected action name and arguments")
            name, args = action["name"], action["arguments"]
            if name not in ("check_upgrade", "submit_upgrade") or not isinstance(args, dict) or set(args) != {"work_order_id", "changes"}:
                raise ValueError("Unknown tool or invalid argument fields")
            if args["work_order_id"] != self.case["work_order_id"] or not isinstance(args["changes"], dict):
                raise ValueError("Invalid work order ID or changes object")
            updates = args["changes"]
            if any(k not in PUBLIC_RELEASES or type(v) is not int or v not in PUBLIC_RELEASES[k] for k, v in updates.items()):
                raise ValueError("Unknown component or unavailable release")
            state = self.case["installed"] | updates
            if name == "check_upgrade":
                if self.remaining == 0 or self.checked_changes is not None:
                    raise ValueError("Submit the previously checked changes")
                checks = probe(state)
                if all(checks.values()):
                    self.checked_changes = updates
                observation = {"feature_checks": checks}
            else:
                if self.checked_changes != updates:
                    raise ValueError("Submit exactly the changes from a check that passed all three features")
                self.done = True
                checks = probe(state)
                meets = permitted(self.case, state)
                best = rank(self.case, optimal(self.case)[0])
                good_rank = rank(self.case, state) == best
                reason = "target_or_pin_violation" if not meets else "suboptimal" if not good_rank else "accepted"
                self.grade = {"success": reason == "accepted", "submitted": True, "reason": reason,
                              "feature_checks": checks, "target_and_pins": meets, "installed": state,
                              "rank": list(rank(self.case, state)), "best_rank": list(best)}
                observation = {"submission_received": True}
        except (ValueError, TypeError, KeyError, RecursionError) as exc:
            observation = {"invalid_action": str(exc)}
        if self.remaining == 1 and self.checked_changes is None:
            self.done = True
            self.grade["reason"] = "no_passing_check"
            observation["end_reason"] = self.grade["reason"]
        self.done = self.done or self.remaining == 0
        return dict(observation, remaining_calls=self.remaining, done=self.done)
