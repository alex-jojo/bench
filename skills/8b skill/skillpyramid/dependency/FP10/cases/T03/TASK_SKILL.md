# Floor Slab Construction Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using existing wall network and split axes, ensuring room boundaries are defined for accurate slab placement.

## Possible Strategies
1. Confirm wall_network and split_axes are available from starting_stock.
2. Execute trace_rooms to define room_boundaries if not already present.
3. Build floor slabs using room_boundaries.
4. Verify floor_slabs output meets room coverage requirements.
5. Publish the final deliverable.

## Retrieved Lessons
- **dependency-fp10-r03**: Requires trace_rooms to generate room_boundaries before building floor slabs, even if wall_network exists.
- **dependency-fp10-r19**: Emphasizes sequential construction with wall components, but floor slabs can be built directly after room boundaries are defined.
- **dependency-fp10-r18**: Highlights work unit management, ensuring sufficient resources (12 work units) for slab construction.

## Execution Checklist
- **Check room_boundaries**: If not in inventory, execute `trace_rooms` to generate them.
- **Build floor slabs**: Use `build_floor_slabs` after confirming room_boundaries are available.
- **Verify output**: Ensure `floor_slabs` covers all enclosed rooms as defined by room_boundaries.
- **Publish**: Use `publish` only when `floor_slabs` is confirmed in the inventory and all required outputs are complete.

## Cautions
- **Room boundary dependency**: If wall_network lacks explicit room definitions, trace_rooms is mandatory to avoid incomplete slabs.
- **Resource allocation**: Ensure sufficient work units (12 available) for slab construction; `build_floor_slabs` consumes 1 work unit.
- **No redundant steps**: Avoid repeating `split_intersections` or `weld_endpoints` as they are already in starting_stock.
- **Submission condition**: Only call `publish` when `floor_slabs` is confirmed and all prior steps are completed.

Current observations and environment feedback always override this skill.