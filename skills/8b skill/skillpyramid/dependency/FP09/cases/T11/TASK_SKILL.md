# Floor Slab Construction Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for all enclosed rooms using calibrated drawing fragments and a validated wall network.

## Possible Strategies
1. Validate availability of calibrated fragments (`east_metric`, `west_metric`) and assembled plan
2. Extract wall axes from the assembled plan
3. Split axes at intersections and weld endpoints to form a coherent wall network
4. Trace enclosed rooms using the wall network
5. Build floor slabs based on room boundaries

## Retrieved Lessons
- **dependency-fp09-r06**: Floor slabs require complete wall network calibration
- **dependency-fp09-r11**: Wall network construction must precede room tracing
- **dependency-fp09-r04**: Network calibration is prerequisite for floor slab creation

## Execution Checklist
- [ ] Inspect inventory to confirm `assembled_plan`, `east_metric`, and `west_metric` are available
- [ ] Execute `extract_wall_axes` from `assembled_plan` to produce `wall_axes`
- [ ] Run `split_intersections` on `wall_axes` to generate `split_axes`
- [ ] Use `weld_endpoints` with `split_axes` to create `wall_network`
- [ ] Call `trace_rooms` using `wall_network` to obtain `room_boundaries`
- [ ] Execute `build_floor_slabs` with `room_boundaries` to produce required output
- [ ] Use `publish` to submit `floor_slabs` when all dependencies are satisfied

## Cautions
- Ensure all wall network construction steps are completed before floor slab creation
- Do not repeat processing operations already in starting_stock
- Verify `room_boundaries` is present before executing `build_floor_slabs`
- Monitor remaining work units (12 available) and calls (14 remaining)
- Avoid using door-related operations (`resolve_door_positions`, `cut_openings`) as they are not required for floor slab delivery

Current observations and environment feedback always override this skill.