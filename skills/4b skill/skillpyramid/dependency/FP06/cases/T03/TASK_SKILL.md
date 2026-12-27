# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete the floor-plan model by generating floor slabs for every enclosed room using existing wall network data and required tools.

## Possible Strategies
1. **Trace Room Boundaries**: Use the existing `wall_network` to identify enclosed rooms and their boundaries.
2. **Build Floor Slabs**: Generate floor slabs for each traced room using the `build_floor_slabs` tool.

## Retrieved Lessons
- **trace_rooms**: Identify room boundaries from the wall network to define areas for floor slabs.
- **build_floor_slabs**: Directly produce the required output `floor_slabs` for each room.

## Execution Checklist
1. **Confirm Wall Network**: Ensure `wall_network` is available and properly connected (from starting stock).
2. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries` for all enclosed spaces.
3. **Build Floor Slabs**: Execute `build_floor_slabs` to create `floor_slabs` for each traced room.
4. **Publish**: Use `publish` only when `floor_slabs` is confirmed in `available_outputs`.

## Cautions
- **Wall Network Integrity**: Verify that `wall_network` is fully connected and does not contain gaps or overlaps.
- **Avoid Redundancy**: Do not reprocess steps already completed (e.g., `split_intersections` or `weld_endpoints` are unnecessary if `wall_network` is valid).
- **Resource Constraints**: Monitor work units and calls to ensure efficient use of limited resources.

Current observations and environment feedback always override this skill.