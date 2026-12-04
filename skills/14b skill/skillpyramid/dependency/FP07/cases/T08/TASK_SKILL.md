# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural floor-plan processing to deliver floor slabs for enclosed rooms from source sheets.

## Possible Strategies
1. Assemble drawing fragments into a unified plan.
2. Process wall axes into a connected network.
3. Trace room boundaries from the wall network.
4. Generate floor slabs using room boundary data.

## Retrieved Lessons
- **dependency-fp07-r08**: Room boundary data (`room_boundaries`) must be explicitly generated via `trace_rooms` before slab generation. Direct submission without this data fails.
- **dependency-fp07-r13**: Slab generation requires a complete wall network (`wall_network`) and room boundaries. Prior steps like `weld_endpoints` and `build_wall_footprints` ensure structural integrity.
- **dependency-fp07-r16**: Workflow sequencing matters. `trace_rooms` must precede `build_floor_slabs`, and `publish` should only occur when all required outputs are confirmed.

## Execution Checklist
1. **Stitch fragments**: Use `stitch_sheets` to assemble source_sheets into an `assembled_plan` if not already present in starting_stock.
2. **Extract axes**: Run `extract_wall_axes` to define wall axes across the plan.
3. **Split intersections**: Execute `split_intersections` to handle crossings and junctions in the axes.
4. **Weld endpoints**: Use `weld_endpoints` to join coincident endpoints into a connected wall network (`wall_network`).
5. **Build wall footprints**: Execute `build_wall_footprints` to create wall footprints from the network.
6. **Trace rooms**: Run `trace_rooms` to identify enclosed rooms and generate `room_boundaries`.
7. **Build floor slabs**: Execute `build_floor_slabs` using the `room_boundaries` to create the required `floor_slabs`.
8. **Verify completeness**: Confirm `floor_slabs` is in the confirmed inventory with no missing dependencies.
9. **Publish deliverable**: Use `publish` only when all required outputs are confirmed.

## Cautions
- Requires explicit room boundary data (`room_boundaries`) before slab generation. Skipping `trace_rooms` will fail `publish`.
- May fail if source_sheets lack room definitions or if `assembled_plan` is not properly stitched.
- Work unit constraints apply: Each processing step consumes 1 work unit. Ensure sufficient `work_units` (12 available) for all steps.
- Avoid reusing incomplete data (e.g., `wall_axes` alone cannot substitute for `room_boundaries`).

Current observations and environment feedback always override this skill.