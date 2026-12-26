# Wall Opening Fabrication

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct wall solids with openings by generating a connected wall network, extruding walls, and cutting openings using door positions.

## Possible Strategies
1. Reuse wall-network-preparation to generate connected wall network (`wall_network`)
2. Extrude walls to full height using `extrude_walls`
3. Resolve door positions with `resolve_door_positions`
4. Cut openings in wall solids using `cut_openings`

## Retrieved Lessons
- wall-network-preparation: Generate connected wall network from assembled plan fragments
- dependency-fp05-r14: Requires `wall_network` before extruding walls
- dependency-fp05-r04: `extrude_walls` must precede `cut_openings`
- dependency-fp05-r08: `resolve_door_positions` must precede `cut_openings`

## Execution Checklist
1. [Verify] Confirm `assembled_plan`, `east_metric`, `west_metric`, `wall_axes`, and `split_axes` are in starting_stock
2. [Process] Execute `weld_endpoints` on `wall_axes` to generate `wall_network` (if not already present)
3. [Process] Run `extrude_walls` to create `wall_solids` from `wall_footprints` (assumed in starting_stock)
4. [Process] Execute `resolve_door_positions` to locate openings in model coordinates
5. [Process] Run `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`
6. [Verify] Confirm `walls_with_openings` is in available_outputs before using `publish`

## Cautions
- Do not repeat processing steps (single-use operations)
- Ensure `wall_network` is complete before extruding walls
- Verify metric calibrations (`east_metric`, `west_metric`) are finalized before cutting openings
- `cut_openings` requires both `wall_solids` and `door_positions` as inputs
- Avoid executing `build_floor_slabs` or `trace_rooms` unless required for dependent deliverables

Current observations and environment feedback always override this skill.