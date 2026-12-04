# Enclosed Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs (`floor_slabs`) for all enclosed rooms using existing wall network topology and assembled plan data.

## Possible Strategies
1. Use preprocessed wall network (`wall_network`) and split axes (`split_axes`) to trace room boundaries
2. Execute `build_floor_slabs` once room boundaries are confirmed
3. Submit via `publish` when deliverable is complete

## Retrieved Lessons
- **generate-room-boundaries**: Confirms room boundaries require `split_axes`, `wall_network`, and `assembled_plan` as prerequisites
- **dependency-fp11-r13**: Shows floor slabs depend directly on room boundaries, not wall solids or openings
- **dependency-fp11-r20**: Validates workflow: `split_intersections` → `weld_endpoints` → `trace_rooms` → `build_floor_slabs`

## Execution Checklist
1. Verify `split_axes` and `wall_network` exist in inventory (already confirmed in starting_stock)
2. Execute `trace_rooms` to produce `room_boundaries` if not already present
3. Confirm `room_boundaries` exists in inventory
4. Execute `build_floor_slabs` using `room_boundaries` as input
5. Verify `floor_slabs` exists in inventory
6. Use `publish` to submit deliverable

## Cautions
- Do not re-run `split_intersections` or `weld_endpoints` as they are already reflected in starting_stock
- Ensure `wall_network` has no gaps or self-intersections before tracing rooms
- Verify work_units (12 available) suffice for `build_floor_slabs` (1 unit required)
- `resolve_door_positions` and `extrude_walls` are unnecessary for this deliverable

Current observations and environment feedback always override this skill.