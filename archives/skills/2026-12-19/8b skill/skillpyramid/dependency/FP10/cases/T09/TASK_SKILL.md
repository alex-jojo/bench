# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors and walls, including all scheduled door openings, by following an optimized processing sequence.

## Possible Strategies
1. Resolve door positions in model coordinates using `resolve_door_positions`
2. Extrude walls from footprints to create `wall_solids`
3. Cut openings in wall solids using resolved door positions
4. Trace room boundaries for floor slab alignment
5. Build floor slabs within identified room boundaries
6. Validate all required outputs before final submission

## Retrieved Lessons
- **Extrude-and-Cut Sequence**: Wall extrusion must precede opening cuts (from `extrude-and-cut`)
- **Floor Slab Prerequisite**: Floor slabs must be constructed before submission (from `dependency-fp10-r04`)
- **Door Position Dependency**: Door positions are required for accurate opening cuts (from `extrude-walls-before-cut-openings`)

## Execution Checklist
1. **Resolve Door Positions**: Use `resolve_door_positions` to determine opening locations
2. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` from existing footprints
3. **Cut Openings**: Apply `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`
4. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries` for slab alignment
5. **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` to create floor slabs
6. **Final Validation**: Inspect `available_outputs` to confirm `floor_slabs` and `walls_with_openings` are present
7. **Submit Model**: Use `publish` when all required outputs are validated

## Cautions
- Work units are limited (12 available), prioritize critical operations
- Ensure `wall_solids` exists before attempting `cut_openings`
- Verify all required outputs are in inventory before submission
- Do not reuse unavailable tools like `split_intersections` or `weld_endpoints` unless confirmed present
- Monitor remaining calls (14 available) to avoid exceeding limits

Current observations and environment feedback always override this skill.