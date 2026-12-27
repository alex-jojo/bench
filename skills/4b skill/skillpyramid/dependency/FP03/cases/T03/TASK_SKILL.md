# Floor Plan Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using wall axes, split intersections, and room boundaries.

## Possible Strategies
1. **Trace room boundaries** to identify enclosed spaces.
2. **Extrude walls** to create full-height wall solids.
3. **Resolve door positions** to align openings with wall axes.
4. **Cut openings** in walls to accommodate doors.
5. **Build floor slabs** using room boundaries and wall data.

## Retrieved Lessons
- **dependency-fp03-r12**: Requires `split_intersections`, `weld_endpoints`, `trace_rooms`, and `build_floor_slabs` in sequence.
- **dependency-fp03-r18**: Uses `resolve-door-positions` to align door openings with wall axes.
- **dependency-fp03-r14**: Ensures `wall_axes` and `split_axes` are available before resolving door positions.

## Execution Checklist
1. **Trace rooms** to extract `room_boundaries` from the plan.
2. **Extrude walls** to generate `wall_solids` (if not already available).
3. **Resolve door positions** using `wall_axes` and `split_axes` to produce `door_positions`.
4. **Cut openings** in `wall_solids` using `door_positions` to create `walls_with_openings`.
5. **Build floor slabs** using `room_boundaries` and `wall_solids` to generate `floor_slabs`.
6. **Publish** the final deliverable once all required outputs are confirmed.

## Cautions
- Ensure `wall_axes`, `split_axes`, and `room_boundaries` are available before building floor slabs.
- Do not repeat completed operations (e.g., `extrude_walls` after `wall_solids` is already produced).
- Verify `door_positions` is generated before cutting openings.
- Use `publish` only when all required artifacts (`floor_slabs`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.