# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

1. Always verify required outputs in starting_stock before processing
2. Follow required processing sequences strictly
3. Validate inventory before publication

Follow this sequence: weld_endpoints → trace_rooms → resolve_door_positions → extrude_walls → cut_openings → build_wall_footprints → stitch_sheets → calibrate_east_sheet/calibrate_west_sheet/calibrate_mosaic. Use inspect after critical outputs (east_metric, wall_axes, split_axes, wall_network, wall_solids) to confirm availability before proceeding.

Always check available_outputs after each processing step. Use the inspect tool to confirm inventory state before executing new operations. Reuse starting_stock outputs like assembled_plan and metric_mosaic. Publish only when all deliverable components (walls_with_openings, door_positions, assembled_plan, metric_mosaic) are confirmed in available_outputs.

## Pre-Processing Checks
- Check if target output is in starting_stock
- Confirm all prerequisite tools are available
- Verify no duplicate processing steps

## Required Processing Sequence
- build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → build_wall_footprints
- stitch_sheets → calibrate_mosaic → resolve_door_positions → publish

## Publication Validation
- Confirm 'walls_with_openings' is in available_outputs
- Ensure 'assembled_plan' and 'metric_mosaic' are confirmed

## Output Verification
- After each tool execution, check available_outputs against required deliverables
- Ensure each step directly contributes to the target output
- Avoid irreversible operations without confirmed output alignment

## Dependency Validation
- Explicitly call 'resolve_door_positions' when 'door_positions' is required
- Before using 'publish', confirm all required artifacts (e.g., 'door_positions') are in confirmed inventory

## Sequence Tracking
- Follow correct processing order to generate required outputs
- Use 'inspect' to track progress and confirm output availability
- Reorder operations only when independent and legal

## Reference
See [Guide](references/workflow-patterns.md) for detailed steps on output verification and sequence tracking.


## File references/workflow-patterns.md

---
name: workflow-patterns
description: Detailed steps for output verification and sequence tracking

## Output Verification
1. After each tool execution, check available_outputs against required deliverables.
2. Ensure each step directly contributes to the target output.
3. Avoid irreversible operations without confirmed output alignment.

## Sequence Tracking
1. Follow the correct processing order to generate required outputs.
2. Use 'inspect' to track progress and confirm output availability.
3. Reorder operations only when independent and legal.

