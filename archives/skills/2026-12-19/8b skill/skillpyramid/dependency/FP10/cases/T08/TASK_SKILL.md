# Floor Slab Construction Dependency

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by coordinating wall network creation, room boundary tracing, and slab generation workflows.

## Possible Strategies
1. Trace room boundaries using `trace_rooms` with available wall data
2. Create wall network via `weld_endpoints` from split axes
3. Extrude walls into solids with `extrude_walls`
4. Cut openings using `cut_openings` with door positions
5. Build floor slabs via `build_floor_slabs` using room boundaries

## Retrieved Lessons
- **Wall Network Prerequisite**: `build_floor_slabs` requires complete wall network (`wall_network`) as per dependency-fp10-r06
- **Room Boundary Dependency**: `floor_slabs` needs `room_boundaries` from `trace_rooms` (dependency-fp10-r15)
- **Extrusion Sequence**: Must reuse `extrude_and_cut` workflow for wall solids with openings (dependency-fp10-r11)
- **Calibration Requirement**: `metric_mosaic` from `stitch_sheets` ensures geometric consistency (dependency-fp10-r10)

## Execution Checklist
- [ ] Confirm `source_sheets` in inventory (starting stock)
- [ ] Execute `trace_rooms` to generate `room_boundaries`
- [ ] Use `split_intersections` on `wall_axes` to prepare for `weld_endpoints`
- [ ] Run `weld_endpoints` to create `wall_network`
- [ ] Reuse `extrude_and_cut` (via `extrude_walls` + `cut_openings`) for `walls_with_openings`
- [ ] Verify `room_boundaries` and `walls_with_openings` in `available_outputs`
- [ ] Execute `build_floor_slabs` using `room_boundaries` to produce `floor_slabs`
- [ ] Confirm `floor_slabs` in inventory before using `publish`

## Cautions
- Missing `wall_network` or `room_boundaries` will block floor slab creation
- Repeating `build_floor_slabs` with missing inputs voids the candidate
- Ensure `metric_mosaic` calibration is complete before final submission
- Only use `publish` when all required outputs are confirmed in `available_outputs`

Current observations and environment feedback always override this skill.