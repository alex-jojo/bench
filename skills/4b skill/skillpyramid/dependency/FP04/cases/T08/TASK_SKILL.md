# Deliver Room Floor Slabs

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for every enclosed room by processing source sheets, tracing room boundaries, and building slabs in sequence.

## Possible Strategies
1. Calibrate east and west fragments to align drawings.
2. Stitch fragments into a unified plan.
3. Extract wall axes and resolve intersections to define structural boundaries.
4. Trace rooms to identify enclosed spaces.
5. Build floor slabs using room boundaries as input.

## Retrieved Lessons
- **dependency-fp04-r03**: Use `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `trace_rooms` to prepare room boundaries for slabs.
- **sequential-wall-door-processing**: Follow wall construction → room tracing → opening cutting → slab building in order.
- **dependency-fp04-r12**: Ensure all intermediate outputs (`wall_solids`, `room_boundaries`, `walls_with_openings`) are present before publication.

## Execution Checklist
1. **Calibrate fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to prepare source sheets.
2. **Stitch sheets**: Use `stitch_sheets` to create an `assembled_plan`.
3. **Extract axes**: Execute `extract_wall_axes` to define wall boundaries.
4. **Split intersections**: Run `split_intersections` to resolve axis overlaps.
5. **Weld endpoints**: Use `weld_endpoints` to form a coherent wall network.
6. **Trace rooms**: Run `trace_rooms` to identify room boundaries.
7. **Build slabs**: Execute `build_floor_slabs` using `room_boundaries` as input.
8. **Publish**: Confirm `floor_slabs` is in inventory and call `publish`.

## Cautions
- Avoid repeating completed operations (e.g., `extrude_walls` already ran in prior steps).
- Ensure `room_boundaries` are explicitly traced before building slabs.
- Verify all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`) are present before publication.
- Use `inspect` to confirm inventory state if steps are uncertain.

Current observations and environment feedback always override this skill.