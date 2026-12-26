# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms by sequentially processing spatial data from source sheets to final output.

## Possible Strategies
1. Calibrate fragments to align drawings
2. Assemble plan from calibrated sheets
3. Extract and process wall axes
4. Define room boundaries through tracing
5. Build floor slabs using room boundaries

## Retrieved Lessons
- **Room Boundaries Dependency**: Requires `trace_rooms` after wall network formation (dependency-fp03-r12)
- **Sequential Processing**: Wall structures must be defined before floor slabs (dependency-fp03-r09)
- **Fragment Calibration**: East/west sheets must be calibrated before assembly (dependency-fp03-r01)

## Execution Checklist
- [ ] **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to create `east_metric` and `west_metric`
- [ ] **Assemble Plan**: Run `stitch_sheets` to produce `assembled_plan`
- [ ] **Extract Axes**: Execute `extract_wall_axes` for `wall_axes`
- [ ] **Split Intersections**: Use `split_intersections` to create `split_axes`
- [ ] **Weld Endpoints**: Run `weld_endpoints` for `wall_network`
- [ ] **Trace Rooms**: Perform `trace_rooms` to generate `room_boundaries`
- [ ] **Build Slabs**: Execute `build_floor_slabs` with `room_boundaries` to produce required output
- [ ] **Submit**: Use `publish` when all artifacts are confirmed

## Cautions
- Missing any prerequisite output (e.g., `room_boundaries`) will block `build_floor_slabs`
- Resource limits (12 work units) may require prioritizing critical steps
- Calibration steps are essential for plan assembly but not directly required for slabs
- Verify inventory with `inspect` after each major operation
- Avoid repeating completed processing steps

Current observations and environment feedback always override this skill.