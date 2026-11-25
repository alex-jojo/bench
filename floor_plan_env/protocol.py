"""Model-facing work orders for the twelve floor-plan dependency graphs."""

import json

from report_refresh_env.grouped import GroupedOrder
from report_refresh_env.grouped_ledger import required_operations


INSPECT_DESCRIPTION = (
    "Read available_outputs and remaining resources. episode_completed_operations lists successful "
    "processing operations in execution order since this work order began. Infer earlier processing "
    "from starting_stock and the applicable rules."
)


FORMATS = ("report",)
OFFICES = tuple(f"FP{i:02d}" for i in range(1, 13))
TARGETS = {
    "door_positions": ("Door-position table", "Deliver the scheduled door positions in model coordinates."),
    "floor_slabs": ("Room floors", "Deliver the floor slab for every enclosed room."),
    "walls_with_openings": ("Wall model", "Deliver the walls with all scheduled openings cut."),
    "complete_model": ("Complete floor-plan model", "Deliver the room floors and walls with all scheduled door openings."),
}
# The original five public examples are paired across all offices.
CASES = {
    "T01": ("complete_model", ()),
    "T02": ("door_positions", ("wall_network",)),
    "T03": ("floor_slabs", ("wall_network",)),
    "T04": ("walls_with_openings", ("wall_network",)),
    "T05": ("walls_with_openings", ("split_axes",)),
}
FP01_CASES = {
    **CASES,
    "T06": ("door_positions", ("west_metric", "east_metric")),
    "T07": ("walls_with_openings", ("west_metric",)),
    "T08": ("floor_slabs", ()),
    "T09": ("complete_model", ("east_metric",)),
    "T10": ("door_positions", ()),
    "T11": ("floor_slabs", ("assembled_plan",)),
    "T12": ("complete_model", ("room_boundaries", "wall_footprints", "door_positions")),
}

# A mosaic survey has one scale reference spanning the seam. Partial handoffs
# therefore contain a stitched plan or a calibrated mosaic.
MOSAIC_CASES = {
    **FP01_CASES,
    "T06": ("door_positions", ("metric_mosaic",)),
    "T07": ("walls_with_openings", ("assembled_plan",)),
    "T09": ("complete_model", ("assembled_plan",)),
}


def cases_for(office):
    if office not in OFFICES:
        raise ValueError(f"Unknown floor-plan instance: {office}")
    return FP01_CASES if int(office[2:]) % 2 else MOSAIC_CASES


STAGES = {
    "calibrate_west_sheet": ("west_metric", "Calibrate the west fragment."),
    "calibrate_east_sheet": ("east_metric", "Calibrate the east fragment."),
    "calibrate_mosaic": ("metric_mosaic", "Calibrate the assembled drawing."),
    "stitch_sheets": ("assembled_plan", "Register the two drawing fragments in a common frame."),
    "extract_wall_axes": ("wall_axes", "Extract wall axes across the plan."),
    "split_intersections": ("split_axes", "Split the axes at crossings and junctions."),
    "weld_endpoints": ("wall_network", "Join coincident endpoints into a wall network."),
    "trace_rooms": ("room_boundaries", "Identify the enclosed rooms and their boundaries."),
    "build_floor_slabs": ("floor_slabs", "Build the room floor slabs."),
    "build_wall_footprints": ("wall_footprints", "Construct the wall footprints."),
    "extrude_walls": ("wall_solids", "Generate the full-height wall solids."),
    "resolve_door_positions": ("door_positions", "Locate each scheduled opening in model coordinates."),
    "cut_openings": ("walls_with_openings", "Cut the scheduled openings in the wall solids."),
}
TOOLS = dict(sorted({
    **{name: {"description": description, "produces": output}
       for name, (output, description) in STAGES.items()},
    "inspect": {"description": INSPECT_DESCRIPTION},
    "publish": {"description": "Export the requested deliverable and end this work order."},
}.items()))

INSTRUCTIONS = """Complete the work order using the fewest calls, including submission. All outputs listed in starting_stock are available before your first action. The inventory includes every intermediate output used to prepare the supplied drawing. Each processing operation that produced a listed output has already run and cannot be repeated.

Each processing tool names the output it produces. Reuse supplied and completed outputs. Perform only the missing processing needed for the requested deliverable. Independent legal operations may be reordered.

Processing is single-use. Repeating completed processing or processing with a missing input permanently voids the only candidate and ends the order. Every attempted action costs one call. Applied processing costs one work unit. With zero work units, processing has no effect. Inspection and publication cost zero work units. Use the specified submission tool only when every artifact required for acceptance of the requested deliverable is in the confirmed inventory. Submission ends the order.

Whenever a receipt includes available_outputs, use that list as the complete current inventory. An invalid_action_format receipt consumes one call and executes zero actions. If the order remains open, choose the next single action from the last confirmed inventory."""

def processing_rules(office):
    number = OFFICES.index(office) + 1
    parents = {
        "split_intersections": ["wall_axes"], "weld_endpoints": ["split_axes"],
        "build_floor_slabs": ["room_boundaries"], "extrude_walls": ["wall_footprints"],
        "cut_openings": ["wall_solids", "door_positions"],
        "trace_rooms": ["wall_network"], "build_wall_footprints": ["wall_network"],
        "resolve_door_positions": ["room_boundaries" if (number - 1) % 4 >= 2 else "wall_network"],
    }
    if number % 2:
        parents.update(calibrate_west_sheet=["source_sheets"], calibrate_east_sheet=["source_sheets"],
                       stitch_sheets=["west_metric", "east_metric"], extract_wall_axes=["assembled_plan"])
    else:
        parents.update(stitch_sheets=["source_sheets"], calibrate_mosaic=["assembled_plan"],
                       extract_wall_axes=["metric_mosaic"])
    if 5 <= number <= 8:
        parents["trace_rooms"] = ["wall_footprints"]
    if number >= 9:
        parents["build_wall_footprints"] = ["room_boundaries"]
    return {name: {"requires_all": inputs, "produces": [STAGES[name][0]]}
            for name, inputs in parents.items()}


class ProtocolOrder(GroupedOrder):
    """Use the grouped-report public protocol and scoring with FP artifact readiness."""

    def _public_state(self, status):
        state = super()._public_state(status)
        if status == "inspected":
            state["episode_completed_operations"] = state.pop("completed_operations")
        return state

    def _apply(self, action):
        status = super()._apply(action)
        if self.failure == "reprocessing_completed_stage" and action["name"] in self.initial_spent_operations:
            self.failure = "reprocessing_initially_spent_operation"
        return status

    def grade(self):
        return {**super().grade(),
                "initial_spent_operations": sorted(self.initial_spent_operations),
                "episode_completed_operations": list(self.completed)}

    def __init__(self, office="FP01", case="T01", wire_format="report"):
        if wire_format not in FORMATS:
            raise ValueError(f"Unknown reference format: {wire_format}")
        self.rules = processing_rules(office)
        target, supplied = cases_for(office)[case]
        self.required_output = target
        self.targets = ("floor_slabs", "walls_with_openings") if target == "complete_model" else (target,)
        self.initial_spent_operations = set()
        for output in supplied:
            self.initial_spent_operations.update(required_operations(self.rules, {"source_sheets"}, output))
        self.available = {"source_sheets", *supplied}
        for name in self.initial_spent_operations:
            self.available.update(self.rules[name]["produces"])
        self.work, self.max_calls = 12, 14
        order_id = "floor-plan-" + case[1:]
        self.task = {"work_order_id": order_id, "initial_work_units": self.work}
        title, description = TARGETS[target]
        self.order = {
            "work_order_id": order_id, "title": title, "target": description,
            "required_output": target,
            "starting_stock": "The supplied drawing contains " + ", ".join(sorted(self.available)) + ".",
            "resources": {"release_candidates": 1, "base_worksheets": 1, "work_units": self.work}, "remaining_calls": self.max_calls,
            "submission_tool": "publish",
        }
        self.public = {"tools": TOOLS, "common_instructions": INSTRUCTIONS}
        self.completed = []
        self.needed = set().union(*(required_operations(self.rules, self.available, t) for t in self.targets))
        self.minimum_calls = len(self.needed) + 1
        self._start_scoring()

    def reference(self):
        return json.dumps({
            "scope": ("The tool catalog is shared across instances. Only tools named in processing may be used "
                      "as processing steps in this instance. Use inspect for inspection and the work order's "
                      "submission_tool for submission."),
            "processing": self.rules,
            "product_acceptance": {t: (["floor_slabs", "walls_with_openings"] if t == "complete_model" else [t])
                                   for t in TARGETS},
            "planning": "Use the supplied outputs and publish when the requested deliverable is ready.",
        }, separators=(",", ":"))

    def _snapshot(self):
        return {"completed": self.completed.copy(), "available": self._available_outputs(),
                "calls": self.calls, "work_units": self.work}

    def _available_outputs(self):
        return sorted(self.available)

    def _process(self, name):
        rule = self.rules.get(name)
        if not rule or not self.available.issuperset(rule["requires_all"]):
            return False
        self.available.update(rule["produces"])
        return True

    def _accepted(self):
        return self.available.issuperset(self.targets)
