"""Component releases, executable feature fixtures and the episode interface."""
import itertools
import json
import re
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


def render(package, state, document):
    requirements = REQUIRES[package][state[package]]
    if package == "Runtime":
        return " ".join(str(ord(c)) for c in document)
    child, allowed = next(iter(requirements.items()))
    if state[child] not in allowed:
        raise ValueError("Incompatible component release")
    payload = render(child, state, document)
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


SYSTEM = """Complete the current software upgrade work order using the supplied installation, available releases, tool interface and any supplied reference.

Return exactly one JSON object with one action per turn:
{"action":{"name":"<listed tool>","arguments":{"work_order_id":"<current ID>","changes":{"<component>":<integer release>}}}}
An optional string "thought" is allowed. Send only the next action and wait for its observation.

Contract:
- This instance has fixed deterministic component compatibility. Every component has exactly one installed release in a shared environment. A feature works when all of its direct and transitive requirements resolve. Preserve export, preview and print.
- Start each proposal from the supplied installation, including any partially staged changes. In changes, specify only releases you want to replace; omitted components keep their original releases. Dictionary order has no effect. You may increase or decrease a release. Do not change pinned releases. There is no automatic dependency resolution.
- check_upgrade runs the three feature checks on a temporary copy and returns pass or fail for each feature. It does not apply the proposal, identify specific dependencies, or evaluate the optimization objective. The submission must include all intended changes, even if checked earlier.
- submit_upgrade applies one proposed manifest and ends the work order. Its receipt hides correctness. Meet the requested releases and pins and keep all three features working. For highest_pdf_then_fewest_changes, first maximize the working PDF release and then minimize the number of changed components. For fewest_changes, minimize that count directly. Equally good manifests receive equal credit.
- Every turn consumes one of the listed calls, including invalid actions. Submit within the budget. Work orders are independent."""


def rule_card():
    rows = ["Compatibility rules for CU01. Each clause lists the accepted release(s) of the required component."]
    for name, versions in REQUIRES.items():
        for version, req in versions.items():
            terms = [child + " " + " or ".join(f"v{x}" for x in allowed) for child, allowed in req.items()]
            rows.append(f"{name} v{version} requires " + (", ".join(terms) or "no other component") + ".")
    return "\n".join(rows)


def messages(case, condition):
    body = dict(case, available_releases=PUBLIC_RELEASES, available_tools=["check_upgrade", "submit_upgrade"],
                remaining_calls=CALL_LIMIT)
    if condition == "given_rules":
        body["reference_context"] = {"kind": "rules", "content": rule_card()}
    elif condition != "direct":
        raise ValueError(condition)
    return [{"role": "system", "content": SYSTEM}, {"role": "user", "content": json.dumps(body)}]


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
        self.done = False
        self.grade = {"success": False, "submitted": False, "reason": "budget_exhausted"}

    def step(self, response):
        if self.done:
            raise RuntimeError("Episode already ended")
        self.remaining -= 1
        try:
            fence = re.fullmatch(r"\s*```(?:json)?\s*\n(.*?)\n?\s*```\s*", response, re.DOTALL)
            obj = json.loads(fence[1] if fence else response, object_pairs_hook=distinct_keys)
            if not isinstance(obj, dict) or set(obj) - {"thought", "action"} or not isinstance(obj.get("thought", ""), str):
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
            checks = probe(state)
            if name == "check_upgrade":
                observation = {"feature_checks": checks}
            else:
                self.done = True
                meets = permitted(self.case, state)
                best = rank(self.case, optimal(self.case)[0])
                good_rank = rank(self.case, state) == best
                reason = ("feature_failure" if not all(checks.values()) else "target_or_pin_violation"
                          if not meets else "suboptimal" if not good_rank else "accepted")
                self.grade = {"success": reason == "accepted", "submitted": True, "reason": reason,
                              "feature_checks": checks, "target_and_pins": meets, "installed": state,
                              "rank": list(rank(self.case, state)), "best_rank": list(best)}
                observation = {"submission_received": True}
        except (ValueError, TypeError, KeyError, RecursionError) as exc:
            observation = {"invalid_action": str(exc)}
        self.done = self.done or self.remaining == 0
        return dict(observation, remaining_calls=self.remaining, done=self.done)
