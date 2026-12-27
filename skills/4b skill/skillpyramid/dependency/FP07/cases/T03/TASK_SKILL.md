# Floor-Plan Floor-Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing architectural data and required processing tools.

## Possible Strategies
1. **Identify Room Boundaries**: Use the existing wall network to trace room boundaries if not already available in starting_stock.
2. **Leverage Existing Data**: Utilize pre-existing wall network and split_axes for efficient processing.
3. **Generate Floor Slabs**: Apply the `build_floor_slabs` tool to create slabs for all enclosed rooms.

## Retrieved Lessons
- **floor-plan-model-orchestration**: Coordinate model assembly using wall network and room boundaries.
- **resolve-door-positions**: Ensure wall/room alignment for accurate slab generation.
- **dependency-fp07-r13**: Optimize resource usage by prioritizing necessary steps (e.g., trace_rooms only if room_boundaries are missing).

## Execution Checklist
1. **Check Inventory**: Confirm `room_boundaries` are in `available_outputs`. If missing:
   - Call `trace_rooms` to generate `room_boundaries`.
2. **Build Floor Slabs**: Execute `build_floor_slabs` using `room_boundaries` and `wall_network`.
3. **Validate Outputs**: Ensure `floor_slabs` is confirmed in `available_outputs`.
4. **Publish**: Call `publish` only when all required artifacts (`floor_slabs`, `room_boundaries`, `assembled_plan`) are confirmed.

## Cautions
- **Resource Constraints**: Avoid redundant processing (e.g., do not re-run `split_intersections` if `split_axes` are already available).
- **Dependency Checks**: Ensure `trace_rooms` is only used when `room_boundaries` are not in starting_stock.
- **Publication Readiness**: Do not call `publish` until all required outputs are confirmed in the inventory.
- **Single-Use Processing**: Do not repeat operations (e.g., `build_floor_slabs` can only be called once).

Current observations and environment feedback always override this skill.