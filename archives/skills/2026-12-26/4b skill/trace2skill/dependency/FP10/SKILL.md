---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify required outputs in available_outputs after each operation. Explicitly call tools that produce critical artifacts (e.g., resolve_door_positions for door_positions) and confirm their presence before publishing.

For deliverables requiring metric accuracy: execute calibrate_mosaic when metric_mosaic is needed, even if it's in starting_stock. Use stitch_sheets to combine fragments when assembled_plan is required, regardless of starting_stock status.

Validate all required artifacts in confirmed inventory before publishing. Use starting_stock artifacts as foundational elements rather than re-creating them. Ensure steps directly contribute to final deliverables (e.g., combine floor_slabs, wall_solids, and door_positions into a unified model).

Follow critical sequence: calibrate_mosaic → extract_wall_axes → split_intersections → weld_endpoints → resolve_door_positions → cut_openings → build_floor_slabs → extrude_walls. Leverage pre-existing outputs from starting stock (e.g., assembled_plan, wall_network) to avoid redundant processing. Confirm all required artifacts (e.g., door_positions, walls_with_openings) are in confirmed inventory before using publish.

### Required Sequence
1. Split wall axes using `split_intersections`
2. Weld endpoints using `weld_endpoints`
3. Trace rooms using `trace_rooms` with `wall_network`
4. Build floor slabs using `build_floor_slabs` after `room_boundaries`
5. Extrude walls using `extrude_walls` after `walls_with_openings`

### Validation Check
Before using any tool, verify all required outputs are present in `available_outputs` using `inspect`
- Always check `available_outputs` before proceeding
- Never publish without confirmed `floor_slabs` and `walls_with_openings`


## Workflow Patterns

## Workflow Patterns

### Assemble Fragments
1. Calibrate east and west sheets (calibrate_east_sheet, calibrate_west_sheet)
2. Stitch sheets (stitch_sheets)
3. Verify assembled_plan is present before publishing

### Avoid Unnecessary Steps
- Only resolve door positions if door_positions is explicitly required by the deliverable
- Skip operations that do not contribute to the final output