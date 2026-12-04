# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to deliver `floor_slabs` for enclosed rooms using pre-assembled plan data.

## Possible Strategies
1. Extract wall axes from `assembled_plan` and process them through splitting, welding, and room boundary tracing to enable slab generation
2. Leverage pre-calibrated metrics (`east_metric`, `west_metric`) without re-calibrating fragments
3. Use direct slab generation from room boundaries without unnecessary intermediate steps

## Retrieved Lessons
- Room boundary identification (via `trace_rooms`) is prerequisite for slab generation (dependency-fp11-r13)
- Workflow requires sequential processing: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs` (dependency-fp11-r20)
- Assembled plan data enables direct wall axis extraction without fragment recalibration (dependency-fp11-r11)

## Execution Checklist
1. [Inspect] Confirm presence of `assembled_plan` and pre-calibrated metrics (`east_metric`, `west_metric`) in starting_stock
2. [Extract Wall Axes] If `wall_axes` not in inventory, execute `extract_wall_axes` on `assembled_plan`
3. [Split Axes] If `split_axes` not in inventory, execute `split_intersections` on `wall_axes`
4. [Weld Endpoints] If `wall_network` not in inventory, execute `weld_endpoints` on `split_axes`
5. [Trace Rooms] If `room_boundaries` not in inventory, execute `trace_rooms` on `wall_network`
6. [Build Slabs] Execute `build_floor_slabs` using `room_boundaries` as input
7. [Verify] Confirm `floor_slabs` exists in inventory
8. [Publish] Use `publish` tool when all required outputs are confirmed

## Cautions
- Avoid recalibrating fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) as metrics are already present in starting_stock
- Ensure wall network topology is complete and non-intersecting before tracing rooms
- Do not execute `resolve_door_positions` or `cut_openings` as they are unnecessary for `floor_slabs` delivery
- Verify all intermediate outputs (`split_axes`, `wall_network`, `room_boundaries`) before proceeding to slab generation

Current observations and environment feedback always override this skill.