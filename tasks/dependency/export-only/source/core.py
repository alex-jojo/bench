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
    "Text": {1: {"Font": [1]}, 2: {"Font": [1]}, 3: {"Font": [2]}},
    "Font": {1: {"Glyph": [2]}, 2: {"Glyph": [3]}},
    "Glyph": {2: {"Runtime": [1]}, 3: {"Runtime": [2]}},
    "Runtime": {1: {}, 2: {}},
}
PUBLIC_RELEASES = {k: sorted(v) for k, v in sorted(REQUIRES.items())}
FEATURES = ("Export",)
CALL_LIMIT = 3
TRAINING_CALL_LIMIT = 8
FIXTURE = "Aa9"
EXPECTED = {"Export": "PDF[65 97 57]"}


class IncompatibleRelease(ValueError):
    def __init__(self, package, dependency):
        super().__init__("Incompatible component release")
        self.link = (package, dependency)


def render(package, state, document):
    requirements = REQUIRES[package][state[package]]
    if package == "Runtime":
        return " ".join(str(ord(c)) for c in document)
    child, allowed = next(iter(requirements.items()))
    if state[child] not in allowed:
        raise IncompatibleRelease(package, child)
    payload = render(child, state, document)
    formats = {"Export": "PDF"}
    return f"{formats[package]}[{payload}]" if package in formats else payload


def probe(state, *, failed_links=None):
    checks = {}
    for name in FEATURES:
        try:
            checks[name] = render(name, state, FIXTURE) == EXPECTED[name]
        except IncompatibleRelease as exc:
            checks[name] = False
            if failed_links is not None:
                failed_links[name] = list(exc.link)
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


TASK = """Complete the current software upgrade work order. Each component has one installed release. Use versions from available_releases."""

ACTION_FORMAT = """Return exactly one JSON object per turn. Its only top-level key is "action". Inside "action", set "name" to a listed tool name and "arguments" to an object with exactly two keys: "work_order_id" and "changes". Copy work_order_id from the current task. Use each key once. End your reply at the closing brace and wait for the observation."""

INSTALLATION_RULES = """For every component C in required, its final version must equal required[C], even when a higher version is already installed. Keep each pinned component at its installed version. Export must work across the entire dependency chain. Compatibility is fixed across work orders.

First check the complete proposed installation, including components you leave unchanged. Discard any installation that violates an exact requirement, a pin, an available-release constraint, or any compatibility rule. Only then compare the remaining installations using the work order's objective. For fewest_changes, minimize the number of components whose versions differ from installed. For highest_pdf_then_fewest_changes, first maximize the PDF version among feasible installations, then minimize that same count. Equally good installations receive equal credit.

Every proposal starts from the original installed snapshot, including its staged changes. In changes, list every component whose chosen version differs from that snapshot and give its chosen integer version. Include the requested component itself whenever its version changes. Omitted components keep their starting versions. Upgrades and downgrades are allowed.

check_upgrade is optional. It tests only whether export works on a temporary copy. submit_upgrade applies the changes you supply and ends the work order. Its receipt acknowledges submission. You may submit directly. Every attempted action consumes one call. When remaining_calls is 1, use submit_upgrade with your best complete proposal."""

SYSTEM = "\n\n".join((TASK, ACTION_FORMAT, INSTALLATION_RULES)) + " Once you have checked the installation, emit the action immediately."


def tool_schema(name, description):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {
            "type": "object",
            "properties": {
                "work_order_id": {"type": "string", "description": "Copy the work_order_id from this task."},
                "changes": {
                    "type": "object",
                    "description": "Map component names to integer releases from available_releases.",
                    "additionalProperties": {"type": "integer"},
                },
            },
            "required": ["work_order_id", "changes"], "additionalProperties": False,
        },
    }}


TOOLS = [
    tool_schema("check_upgrade", "Test export with the proposed changes on a temporary copy."),
    tool_schema("submit_upgrade", "Apply the proposed changes to the starting installation and end the work order."),
]


def rule_card():
    lines = ["Use only the releases explicitly allowed by each rule."]
    for component, versions in REQUIRES.items():
        for version, dependencies in versions.items():
            release = f"{component}={version}"
            if not dependencies:
                lines.append(f"{release} has no dependencies.")
            for dependency, allowed in dependencies.items():
                choices = " or ".join(f"{dependency}={value}" for value in allowed)
                lines.append(f"{release} requires {choices} only.")
    return "\n".join(lines)


def public_interface():
    return {"system": SYSTEM, "available_releases": PUBLIC_RELEASES, "call_budget": CALL_LIMIT,
            "submission_tool": "submit_upgrade", "tools": TOOLS}


def messages(case, condition):
    interface = public_interface()
    body = {
        "work_order_id": case["work_order_id"], "target": case["request"],
        "installed": case["installed"], "required": case["required"], "pinned": case["pinned"],
        "objective": case["objective"], "available_releases": interface["available_releases"],
        "submission_tool": interface["submission_tool"], "remaining_calls": case.get("call_budget", interface["call_budget"]), "tools": interface["tools"],
    }
    if case.get("diagnose_failed_checks"):
        body["check_feedback"] = "A failed temporary export check reports the first incompatible component and its dependency."
    if condition == "given_rules":
        body["reference_context"] = {"kind": "rules", "content": rule_card()}
    elif condition != "direct":
        raise ValueError(condition)
    return [{"role": "system", "content": interface["system"]},
            {"role": "user", "content": json.dumps(body, ensure_ascii=False, separators=(",", ":"))}]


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
        self.remaining = case.get("call_budget", CALL_LIMIT)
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
            failed_links = {} if name == "check_upgrade" and self.case.get("diagnose_failed_checks") else None
            checks = probe(state, failed_links=failed_links)
            if name == "check_upgrade":
                observation = {"feature_checks": checks}
                if failed_links:
                    observation["failed_link"] = failed_links["Export"]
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
