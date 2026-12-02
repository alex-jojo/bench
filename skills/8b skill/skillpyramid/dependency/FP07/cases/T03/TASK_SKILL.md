# Floor Slab Construction for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by tracing room boundaries from an existing wall network and executing the final slab construction.

## Possible Strategies
1. Verify room boundaries exist via `inspect`; if missing, trace them using `trace_rooms` on the existing `wall_network`.
2. Execute `build_floor_slabs` using the traced `room_boundaries` and `assembled_plan` to produce the required deliverable.
3. Confirm `floor_slabs` are in inventory before submitting.

## Retrieved Lessons
- **wall-network-preparation**: Requires splitting intersections, welding endpoints, and tracing rooms to establish boundaries.
- **dependency-fp07-r13**: Explicitly enforces `trace_rooms` before `build_floor_slabs` to ensure valid room boundaries.
- **dependency-fp07-r01**: Confirms `assembled_plan` and `wall_network` are foundational inputs for slab construction.

## Execution Checklist
- **Check Inventory**: Use `inspect` to confirm `room_boundaries` exist. If not present:
  - Run `trace_rooms` on `wall_network` to produce `room_boundaries`.
- **Build Floor Slabs**: Execute `build_floor_slabs` with `room_boundaries` and `assembled_plan` as inputs.
- **Verify Output**: Use `inspect` to confirm `floor_slabs` are in inventory.
- **Submit Deliverable**: Call `publish` only when `floor_slabs` are confirmed in inventory.

## Cautions
- Assumes `wall_network` is already prepared; missing `room_boundaries` requires tracing.
- Cannot omit `trace_rooms` if `room_boundaries` are not pre-existing.
- Final submission via `publish` depends on successful `floor_slabs` generation.

Current observations and environment feedback always override this skill.