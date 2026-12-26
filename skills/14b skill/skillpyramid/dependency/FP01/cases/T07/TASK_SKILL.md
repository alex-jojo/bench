# Wall Model with Openings Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings (`walls_with_openings`) by executing plan preparation, wall generation, and opening placement steps

## Possible Strategies
1. Calibrate drawing fragments and assemble plan data using plan-preparation-workflow
2. Generate wall solids through extrusion
3. Locate openings in model coordinates
4. Cut openings into wall solids
5. Submit via `publish` when `walls_with_openings` is confirmed

## Retrieved Lessons
- Plan preparation workflow requires stitching sheets, calibrating fragments, extracting and splitting axes, welding endpoints, and tracing rooms (from plan-preparation-workflow)
- Wall construction requires `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` sequence (from dependency-fp01-r17)
- Resource-constrained execution must verify inventory state before each operation (from dependency-fp01-r08)

## Execution Checklist
1. [Inspect] Confirm starting_stock contains `source_sheets` and `west_metric`
2. [Calibrate east fragment] Use `calibrate_east_sheet` if `east_metric` is missing
3. [Stitch sheets] Execute `stitch_sheets` to produce `assembled_plan`
4. [Extract wall axes] Run `extract_wall_axes` → produces `wall_axes`
5. [Split axes] Execute `split_intersections` → produces `split_axes`
6. [Weld endpoints] Run `weld_endpoints` → produces `wall_network`
7. [Trace rooms] Execute `trace_rooms` → produces `room_boundaries`
8. [Build wall footprints] Use `build_wall_footprints` → produces `wall_footprints`
9. [Extrude walls] Run `extrude_walls` → produces `wall_solids`
10. [Resolve door positions] Execute `resolve_door_positions` → produces `door_positions`
11. [Cut openings] Run `cut_openings` with `wall_solids` and `door_positions` → produces `walls_with_openings`
12. [Publish] Use `publish` only when `walls_with_openings` is confirmed in inventory

## Cautions
- Must ensure all plan preparation steps complete before wall operations
- Repeating completed processing or processing with missing inputs voids the order
- Verify inventory state with `inspect` before each operation
- `cut_openings` requires both `wall_solids` and `door_positions` as inputs
- Starting stock must include at least one calibrated fragment (east_metric/west_metric)

Current observations and environment feedback always override this skill.