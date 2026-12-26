# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with floor slabs, walls, and door openings using calibrated drawings and room tracing.

## Possible Strategies
1. Trace room boundaries from source sheets to establish spatial relationships
2. Resolve door positions using room boundaries and calibrated wall data
3. Extrude wall footprints into full-height solids
4. Cut openings in walls based on resolved door positions
5. Calibrate and assemble east/west fragments if needed
6. Verify all required outputs are available before final submission

## Retrieved Lessons
- **Room Boundary Tracing**: Use `trace_rooms` with existing `wall_network` to get `room_boundaries` (dependency-fp03-r18)
- **Door Position Resolution**: Requires both `room_boundaries` and calibrated wall data (`east_metric`, `west_metric`) (dependency-fp03-r15)
- **Wall Extrusion Sequence**: Must extrude walls before cutting openings to create `wall_solids` (dependency-fp03-r08)
- **Calibration Integration**: Use existing `assembled_plan` from starting stock instead of recalibrating (dependency-fp03-r18)

## Execution Checklist
- [ ] **Inspect** starting inventory: Confirm `east_metric`, `source_sheets`, and `wall_network` are available
- [ ] **Trace Rooms**: Execute `trace_rooms` to generate `room_boundaries` from `wall_network`
- [ ] **Resolve Door Positions**: Run `resolve_door_positions` using `room_boundaries` and `wall_solids`
- [ ] **Build Floor Slabs**: Use `build_floor_slabs` with `room_boundaries` for alignment
- [ ] **Extrude Walls**: Apply `extrude_walls` to create `wall_solids` from `wall_footprints`
- [ ] **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions`
- [ ] **Inspect Final Inventory**: Verify `floor_slabs`, `wall_solids`, `walls_with_openings`, and `assembled_plan` are present
- [ ] **Publish**: Use `publish` when all required outputs are confirmed

## Cautions
- Do not repeat `trace_rooms` or `resolve_door_positions` after successful execution
- Missing `wall_solids` or `door_positions` will block subsequent operations
- Starting stock includes `assembled_plan` - avoid redundant calibration steps
- Ensure `wall_network` is complete before tracing rooms
- Final submission requires all four core outputs: floor slabs, walls with openings, room boundaries, and assembled plan

Current observations and environment feedback always override this skill.