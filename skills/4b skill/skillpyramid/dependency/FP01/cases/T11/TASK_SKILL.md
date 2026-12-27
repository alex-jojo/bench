# Floor Slab Generation for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room using a coordinated sequence of wall processing steps, ensuring required outputs are available before invoking `build_floor_slabs`.

## Possible Strategies
1. Use `trace_rooms` to identify room boundaries from the assembled plan.
2. Extract wall axes and split intersections to define wall segments.
3. Weld endpoints into a continuous wall network.
4. Extrude walls to full height using defined axes.
5. Resolve door positions and cut openings in wall solids.
6. Call `build_floor_slabs` to produce the required output.

## Retrieved Lessons
- **build_floor_slabs is critical**: No other tool produces `floor_slabs` directly (dependency-fp01-r15).
- **Sequence dependency**: Wall processing must precede `build_floor_slabs` (dependency-fp01-r10).
- **Missing output resolution**: Ensure all prerequisites (room_boundaries, wall_network) are validated before final steps (dependency-fp01-r03).

## Execution Checklist
1. **`trace_rooms`**: Confirm `room_boundaries` are in inventory.  
2. **`extract_wall_axes`**: Extract axes from the assembled plan.  
3. **`split_intersections`**: Split axes at crossings to define wall segments.  
4. **`weld_endpoints`**: Join coincident endpoints into a wall network.  
5. **`extrude_walls`**: Generate full-height wall solids from defined axes.  
6. **`resolve_door_positions`**: Locate scheduled openings in model coordinates.  
7. **`cut_openings`**: Cut openings in wall solids to create openings.  
8. **`build_floor_slabs`**: Produce floor slabs for all enclosed rooms.  
9. **`publish`**: Submit deliverable only when `floor_slabs` are confirmed in inventory.

## Cautions
- **No prior calls to `build_floor_slabs`**: Repeating this step voids the candidate.  
- **Validate room boundaries**: Ensure `room_boundaries` are present before wall processing.  
- **Order dependency**: Resolve openings before cutting them.  
- **Resource constraints**: Monitor `work_units` and `remaining_calls` to avoid exceeding limits.  

Current observations and environment feedback always override this skill.