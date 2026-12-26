# Floor Slab Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for all enclosed rooms by executing sequential wall preparation and slab construction steps.

## Possible Strategies
1. Trace rooms to identify boundaries
2. Prepare wall footprints and extrude walls
3. Resolve door positions for openings
4. Build floor slabs using room boundaries

## Retrieved Lessons
- Wall preparation (build_wall_footprints → extrude_walls → resolve_door_positions) is required before floor slabs
- Room boundaries must exist before slab construction
- Wall preparation sequence provides critical prerequisites for room tracing

## Execution Checklist
1. **Check Inventory**: Confirm `assembled_plan` and `metric_mosaic` are available
2. **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries`
3. **Build Wall Footprints**: Use `build_wall_footprints` to create wall footprints
4. **Extrude Walls**: Run `extrude_walls` to generate `wall_solids`
5. **Resolve Doors**: Execute `resolve_door_positions` to determine opening locations
6. **Build Slabs**: Run `build_floor_slabs` using `room_boundaries` and wall data
7. **Verify Outputs**: Confirm `floor_slabs` is in inventory before finalizing

## Cautions
- Missing wall preparation steps will block slab construction
- Repeating operations after completion voids the candidate
- Must verify all inputs exist before processing
- Cannot proceed without `room_boundaries` or wall solids

Current observations and environment feedback always override this skill.