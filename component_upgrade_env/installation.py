"""Locked-release installation work orders."""
import json

from .core import EXPECTED, FEATURES, FIXTURE, render
from report_refresh_env.grouped import GroupedOrder
from report_refresh_env.protocol import ACTION_INSTRUCTION, INSPECT_DESCRIPTION, messages as work_order_messages, resources
from .install_profiles import CONTRACTS, GRAPHS, LOCKFILE, PARENTS, instance_of


INSTALL = {"install_" + name.lower(): name for name in sorted(LOCKFILE)}
WORK_UNITS = len(LOCKFILE)
SUBMIT = "submit_installation"


def output(component):
    return component.lower() + "_ready"


TOOLS = {tool: {"description": f"Install the locked {name} component on the work image.",
                "produces": output(name)} for tool, name in INSTALL.items()}
TOOLS["inspect"] = {"description": INSPECT_DESCRIPTION}
TOOLS[SUBMIT] = {"description": "Submit the work image for the requested outputs and end the work order."}

COMMON_INSTRUCTIONS = """Complete the work order using the fewest calls, including submission. Each component has one supplier-locked release. All outputs named in starting_stock are ready on the supplied image before your first action.

Each installation tool names the output it produces. Reuse supplied and completed outputs. Install only the missing components needed for required_output. Independent legal installations may be reordered. The available_outputs list describes the current image, including supplied outputs.

Installation is single-use. Installing a component that is already ready or installing with a missing prerequisite permanently voids the only image and ends the order. Every attempted action costs one call. An installation attempt costs one work unit when a unit is available. With no work units left, installation has no effect. Inspection and submission cost zero work units. Submit when every requested output is ready. Submission ends the order."""

TURN_GUIDANCE = (
    "Choose only the next tool call. End your reply immediately after its closing brace and wait for the "
    "environment receipt. If several steps are needed, send only the first. Send any later tool call, "
    "including submission, in a separate turn. If the receipt says invalid_action_format, no action from "
    "that reply was executed."
)
SYSTEM = COMMON_INSTRUCTIONS + ACTION_INSTRUCTION + "\n\n" + TURN_GUIDANCE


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
        "required_output": " AND ".join(output(c) for c in case["targets"]),
        "starting_stock": receipt + " The supplier has performed no other listed installations.",
        "resources": resources(WORK_UNITS),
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
    if condition == "given_rules" and not context:
        kind, context = "rules", rule_card(instance_of(case))
    elif condition == "direct" and not context:
        kind = "none"
    elif condition in ("skill", "experiences") and context.strip():
        kind = condition
    else:
        raise ValueError("Invalid reference condition")
    return work_order_messages(COMMON_INSTRUCTIONS, public_order(case), TOOLS, kind, context,
                               turn_guidance=TURN_GUIDANCE)


class Episode(GroupedOrder):
    turn_guidance = TURN_GUIDANCE

    def __init__(self, case):
        self.case = case
        self.instance = instance_of(case)
        self.graph = GRAPHS[self.instance]
        self.ready = set(case["stock"])
        self.initial_spent_operations = {name for name, component in INSTALL.items() if component in self.ready}
        self.order = public_order(case)
        self.public = {"tools": TOOLS, "common_instructions": COMMON_INSTRUCTIONS}
        self.needed = {"install_" + c.lower() for c in prerequisites(case["targets"], self.graph) - self.ready}
        self.work, self.max_calls = WORK_UNITS, self.order["remaining_calls"]
        self.task = {"work_order_id": case["work_order_id"], "initial_work_units": self.work}
        self.minimum_calls = len(self.needed) + 1
        self.completed = []
        self._start_scoring(show_process_score=True)

    def _available_outputs(self):
        return sorted(output(c) for c in self.ready)

    def _snapshot(self):
        return {"ready": sorted(self.ready), "completed": self.completed.copy(),
                "calls": self.calls, "work_units": self.work}

    def _process(self, name):
        component = INSTALL[name]
        if not self.ready.issuperset(self.graph[component]):
            return False
        self.ready.add(component)
        return True

    def _accepted(self):
        state = {c: LOCKFILE[c] for c in self.ready}
        return all(c in state for c in self.case["targets"]) and all(
            render(c, state, FIXTURE, CONTRACTS[self.instance]) == EXPECTED[c]
            for c in self.case["targets"] if c in FEATURES)

    @property
    def grade(self):
        return super().grade()

    def step(self, response, usable=True):
        return super().step(response, usable)["observation"]
