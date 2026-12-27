# Resolve Door Positions Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` in model coordinates by resolving scheduled openings using available plan metrics and assembled drawings.

## Possible Strategies
1. Check inventory for `door_positions` using `inspect`.
2. If missing, execute `resolve_door_positions` with available inputs: `wall_axes`, `room_boundaries`, and `wall_network`.
3. Validate `door_positions` presence before publishing.

## Retrieved Lessons
- **resolve-door-positions**: Directly produces `door_positions` when wall axes, room boundaries, and wall networks are available.
- **dependency-fp12-r14**: Validates `door_positions` presence in inventory before triggering resolution.
- **dependency-fp12-r15**: Requires metric alignment between `wall_network` and `metric_mosaic` for accurate door placement.

## Execution Checklist
1. **Inspect inventory** to confirm `door_positions` is missing.
2. **Call `resolve_door_positions`** with available inputs:
   - `wall_axes` (from `extract_wall_axes`)
   - `room_boundaries` (from `trace_rooms`)
   - `wall_network` (from `weld_endpoints`)
3. **Validate `door_positions`** is generated and confirmed in inventory.
4. **Publish** the deliverable when all required outputs are confirmed.

## Cautions
- Requires `assembled_plan` and `metric_mosaic` for coordinate alignment.
- Insufficient work units (12) may limit subsequent operations.
- Cannot skip `resolve_door_positions` if door positions are needed for `cut_openings`.
- Publication is only valid when `door_positions` is confirmed in inventory.
- Resource constraints (14 calls, 1 release candidate) must be respected.