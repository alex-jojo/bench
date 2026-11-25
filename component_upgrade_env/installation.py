"""Locked-release installation work orders."""
import json

from .core import EXPECTED, FEATURES, FIXTURE, distinct_keys, render
from .install_profiles import CONTRACTS, GRAPHS, LOCKFILE, PARENTS, instance_of


INSTALL = {"install_" + name.lower(): name for name in sorted(LOCKFILE)}
WORK_UNITS = len(LOCKFILE)
SUBMIT = "submit_installation"


def output(component):
    return component.lower() + "_ready"


TOOLS = {tool: {"description": f"Install the locked {name} component on the work image.",
                "produces": output(name)} for tool, name in INSTALL.items()}
TOOLS["inspect"] = {"description": "Read the ready outputs, installations completed on this order, and remaining resources."}
TOOLS[SUBMIT] = {"description": "Submit the work image for the requested outputs and end the work order."}

COMMON_INSTRUCTIONS = """Complete the work order using the fewest calls, including submission. Each component has one supplier-locked release. All outputs named in starting_stock are ready on the supplied image before your first action.

Each installation tool names the output it produces. Reuse supplied and completed outputs. Install only the missing components needed for required_output. Independent legal installations may be reordered. The available_outputs list describes the current image, including supplied outputs.

Installation is single-use. Installing a component that is already ready or installing with a missing prerequisite permanently voids the only image and ends the order. Every attempted action costs one call. An installation attempt costs one work unit when a unit is available. With no work units left, installation has no effect. Inspection and submission cost zero work units. Submit when every requested output is ready. Submission ends the order."""

SYSTEM = COMMON_INSTRUCTIONS + """

Choose the next action using starting_stock and the observations received so far. When an observation includes available_outputs, use that list as the current installation state.

Return exactly one JSON object in this format:
{"action":{"name":"<listed tool>","arguments":{"work_order_id":"<current ID>"}}}
All tools take only the current work_order_id. Output only the next action, then stop and wait for the environment's observation.

If the observation reports invalid_action, zero actions from the rejected response were executed. The installed components are unchanged, and one call has been consumed. Choose a single action from the last confirmed installation state.

Treat an installation as successful only when the environment confirms it. Submit only when every requested output is confirmed ready."""


def prerequisites(components, parents=PARENTS):
    """Include the components themselves and every required input."""
    needed = set(components)
    pending = list(needed)
    while pending:
        for parent in parents[pending.pop()]:
            if parent not in needed:
                needed.add(parent)
                pending.append(parent)
    return needed


def public_order(case):
    stock = sorted(output(c) for c in case["stock"])
    receipt = ("The supplied image already contains " + ", ".join(stock) + "."
               if stock else "The supplied image has no ready component outputs.")
    return {
        "work_order_id": case["work_order_id"],
        "title": case["title"],
        "target": case["target"],
        "required_output": [output(c) for c in case["targets"]],
        "starting_stock": receipt + " The supplier has performed no other listed installations.",
        "resources": {"work_images": 1, "work_units": WORK_UNITS},
        "remaining_calls": WORK_UNITS + 2,
        "submission_tool": SUBMIT,
    }


def rule_card(instance="CU01"):
    return json.dumps({
        "scope": "These installation rules apply to every work order in this instance.",
        "processing": {tool: {"requires_all": [output(p) for p in GRAPHS[instance][c]],
                              "produces": [output(c)]} for tool, c in INSTALL.items()},
        "planning": "Reuse ready outputs. Install missing prerequisites and submit when every output in required_output is ready.",
    }, separators=(",", ":"))


def messages(case, condition="direct", context=""):
    body = {**public_order(case), "tools": TOOLS}
    if condition == "given_rules" and not context:
        body["reference_context"] = {"kind": "rules", "content": rule_card(instance_of(case))}
    elif condition == "skill" and context.strip():
        body["reference_context"] = {"kind": "skill", "content": context}
    elif condition != "direct" or context:
        raise ValueError("Invalid reference condition")
    return [{"role": "system", "content": SYSTEM},
            {"role": "user", "content": json.dumps(body, separators=(",", ":"))}]


class Episode:
    def __init__(self, case):
        self.case = case
        self.instance = instance_of(case)
        self.graph = GRAPHS[self.instance]
        self.ready = set(case["stock"])
        self.needed = prerequisites(case["targets"], self.graph) - self.ready
        self.completed = []
        self.calls = 0
        self.work = WORK_UNITS
        self.remaining = WORK_UNITS + 2
        self.done = self.submitted = self.success = False
        self.reason = "in_progress"

    @property
    def grade(self):
        minimum = len(self.needed) + 1
        earned = len(self.needed.intersection(self.completed))
        return {"success": self.success, "submitted": self.submitted, "reason": self.reason,
                "minimum_calls": minimum, "success_and_optimal": self.success and self.calls == minimum,
                "necessary_output_process_score": (earned + int(self.success)) / minimum}

    def _apply(self, name):
        if name == "inspect":
            return {"status": "inspected", "completed_operations": ["install_" + c.lower() for c in self.completed]}
        if name == SUBMIT:
            self.done = self.submitted = True
            state = {c: LOCKFILE[c] for c in self.ready}
            self.success = all(c in state for c in self.case["targets"]) and all(
                render(c, state, FIXTURE, CONTRACTS[self.instance]) == EXPECTED[c]
                for c in self.case["targets"] if c in FEATURES)
            self.reason = "accepted" if self.success else "missing_requested_output"
            return {"status": self.reason}
        if not self.work:
            return {"status": "no_work_units"}
        self.work -= 1
        component = INSTALL[name]
        if component in self.ready or not all(p in self.ready for p in self.graph[component]):
            self.done = True
            self.reason = "repeated_installation" if component in self.ready else "missing_prerequisite"
            return {"status": "image_void", "reason": self.reason}
        self.ready.add(component)
        self.completed.append(component)
        return {"status": "installed", "produced": output(component)}

    def step(self, response):
        if self.done:
            raise RuntimeError("Episode already ended")
        self.calls += 1
        self.remaining -= 1
        try:
            obj = json.loads(response, object_pairs_hook=distinct_keys)
            if not isinstance(obj, dict) or set(obj) != {"action"}:
                raise ValueError("Expected one action object")
            action = obj["action"]
            if not isinstance(action, dict) or set(action) != {"name", "arguments"}:
                raise ValueError("Expected action name and arguments")
            if not isinstance(action["name"], str) or action["name"] not in TOOLS:
                raise ValueError("Unknown tool")
            if action["arguments"] != {"work_order_id": self.case["work_order_id"]}:
                raise ValueError("Supply only the current work_order_id")
            obs = self._apply(action["name"])
        except (ValueError, TypeError, RecursionError) as exc:
            obs = {"status": "invalid_action", "error": str(exc)}
        if not self.done and not self.remaining:
            self.done = True
            self.reason = "call_budget_exhausted"
        if obs["status"] in ("installed", "inspected"):
            obs["available_outputs"] = sorted(output(c) for c in self.ready)
        return dict(obs, work_units=self.work, remaining_calls=self.remaining, done=self.done)
