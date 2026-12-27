# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using available architectural data when the required output is missing.

## Possible Strategies
1. Check inventory for `door_positions` via `inspect`.
2. If missing, execute `resolve_door_positions` tool to generate coordinates.
3. Validate output before publishing.

## Retrieved Lessons
- `resolve_door_positions` requires `wall_axes`, `room_boundaries`, and `wall_network` for accurate door placement.
- Calibration tools (`calibrate_east_sheet`, `calibrate_west_sheet`) and assembly tools (`stitch_sheets`) ensure fragment alignment.
- `weld_endpoints` and `trace_rooms` are prerequisites for resolving door positions.

## Execution Checklist
1. **Inspect inventory** to confirm `door_positions` is available.
2. **Run `resolve_door_positions`** if `door_positions` is missing:
   - Requires: `wall_axes` (from `extract_wall_axes`), `room_boundaries` (from `trace_rooms`), `wall_network` (from `weld_endpoints`).
3. **Validate** `door_positions` is in confirmed inventory.
4. **Publish** when all requirements are met.

## Cautions
- Only trigger `resolve_door_positions` when `door_positions` is explicitly missing.
- Avoid redundant calibrations if fragments are already processed.
- Ensure `wall_axes`, `room_boundaries`, and `wall_network` are available before resolving door positions.
- Single-use processing: Repeating `resolve_door_positions` voids the candidate.

Current observations and environment feedback always override this skill.