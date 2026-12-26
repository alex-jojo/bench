# Complete Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with floors and walls featuring scheduled door openings by sequentially executing wall processing, room definition, structural assembly, and final calibration.

## Possible Strategies
1. **Wall Network Construction**: Extract axes, split intersections, and weld endpoints to form a coherent wall network
2. **Wall and Room Definition**: Build wall footprints, extrude to full height, and trace rooms to define spatial boundaries
3. **Structural Assembly**: Create floor slabs using room boundaries, resolve door positions, and cut openings in wall solids
4. **Final Calibration**: Align fragments and publish the complete model

## Retrieved Lessons
- **Wall Network Construction**: Must execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to form a functional wall network (from dependency-fp08-r05)
- **Door Openings Dependency**: Requires `extrude_walls` and `resolve_door_positions` before `cut_openings` (from dependency-fp08-r06)
- **Floor Slabs Prerequisite**: `build_floor_slabs` must complete before `publish` to satisfy the "complete_model" deliverable (from dependency-fp08-r03)
- **Calibration Sequence**: Requires `calibrate_east_sheet` and `calibrate_west_sheet` before final `calibrate_mosaic` (from sequential-processing-complete-floor-plan)

## Execution Checklist
1. **Wall Network Construction**
   - Execute: `extract_wall_axes` (produces wall_axes)
   - Execute: `split_intersections` (produces split_axes)
   - Execute: `weld_endpoints` (produces wall_network)

2. **Wall and Room Definition**
   - Execute: `build_wall_footprints` (uses wall_network)
   - Execute: `extrude_walls` (produces wall_solids)
   - Execute: `trace_rooms` (produces room_boundaries)

3. **Structural Assembly**
   - Execute: `build_floor_slabs` (uses room_boundaries and wall_footprints)
   - Execute: `resolve_door_positions` (produces door_positions)
   - Execute: `cut_openings` (uses wall_solids and door_positions)

4. **Final Calibration**
   - Execute: `calibrate_east_sheet` (produces east_metric)
   - Execute: `calibrate_west_sheet` (produces west_metric)
   - Execute: `calibrate_mosaic` (uses east_metric and west_metric)
   - Execute: `publish` (requires floor_slabs, walls_with_openings, and metric_mosaic)

## Cautions
- **Strict Sequential Execution**: Earlier steps must complete before later dependencies (e.g., wall extrusion before door resolution)
- **No Repeating Operations**: Single-use tools cannot be reused after initial execution
- **Calibration Dependency**: Final `calibrate_mosaic` requires both east and west fragment calibrations
- **Publication Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are present before calling `publish`

Current observations and environment feedback always override this skill.