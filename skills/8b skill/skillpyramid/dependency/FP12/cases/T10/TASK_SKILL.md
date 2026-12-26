# Door Position Resolution in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by assembling drawing fragments, calibrating coordinate systems, and executing prerequisite processing steps.

## Possible Strategies
1. Assemble source_sheets into a common coordinate system using `stitch_sheets`
2. Calibrate east/west fragments for metric alignment via `calibrate_east_sheet`/`calibrate_west_sheet`
3. Create metric mosaic using `calibrate_mosaic`
4. Extract wall axes with `extract_wall_axes`
5. Split axes at intersections using `split_intersections`
6. Weld endpoints into wall network via `weld_endpoints`
7. Trace room boundaries with `trace_rooms`
8. Build floor slabs using `build_floor_slabs`
9. Resolve door positions using `resolve_door_positions`

## Retrieved Lessons
- **Calibration Sequence**: `calibrate_east_sheet` → `calibrate_west_sheet` → `calibrate_mosaic` ensures metric alignment (dependency-fp12-r01)
- **Wall Preparation**: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `trace_rooms` creates valid wall network (dependency-fp12-r01)
- **Floor Precondition**: `build_floor_slabs` must precede `publish` to satisfy complete_model requirements (dependency-fp12-r04)
- **Order Dependency**: `resolve_door_positions` requires fully formed wall network and room boundaries (dependency-fp12-r02)

## Execution Checklist
- Confirm `assembled_plan` is available from `stitch_sheets`
- Verify `east_metric` and `west_metric` from calibration steps
- Ensure `metric_mosaic` is generated via `calibrate_mosaic`
- Check `wall_axes` from `extract_wall_axes`
- Confirm `split_axes` from `split_intersections`
- Validate `wall_network` via `weld_endpoints`
- Confirm `room_boundaries` from `trace_rooms`
- Execute `build_floor_slabs` for floor slabs
- Run `resolve_door_positions` to generate `door_positions`
- Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Missing `wall_network` or `room_boundaries` invalidates door position resolution
- Coordinate system misalignment between fragments causes calibration failures
- Processing order affects output validity (extrusion before openings)
- Floor slabs must be built before publication to satisfy complete_model requirements
- Repeating steps or using missing inputs voids the candidate and ends the order

Current observations and environment feedback always override this skill.