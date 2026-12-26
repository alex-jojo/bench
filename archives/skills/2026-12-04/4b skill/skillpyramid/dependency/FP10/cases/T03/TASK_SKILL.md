# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using the wall network and room boundary data from the supplied drawing.

## Possible Strategies
1. **Trace Room Boundaries**: Use the existing wall network to identify enclosed rooms and their boundaries.
2. **Build Floor Slabs**: Generate floor slabs for each traced room using the identified boundaries.

## Retrieved Lessons
- **trace_rooms**: Extract room boundaries from the wall network to define areas for floor slabs.
- **build_floor_slabs**: Directly produce floor slabs from room boundaries, leveraging pre-existing wall network data.

## Execution Checklist
1. **Inspect Inventory**: Confirm that `wall_network` and `split_axes` are available (already present in starting stock).
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` for all enclosed rooms.
3. **Build Floor Slabs**: Run `build_floor_slabs` to create `floor_slabs` for each traced room.
4. **Verify Output**: Ensure `floor_slabs` is confirmed in the inventory.
5. **Submit**: Use `publish` to finalize the deliverable when all artifacts are validated.

## Cautions
- **Missing Floor Slabs**: Ensure `build_floor_slabs` is executed, as its absence invalidates the final submission.
- **Redundant Processing**: Avoid repeating steps like `split_intersections` or `weld_endpoints` since their outputs are already in the starting stock.
- **Order Dependency**: `trace_rooms` must precede `build_floor_slabs` to ensure room boundaries are defined before generating slabs.

Current observations and environment feedback always override this skill.