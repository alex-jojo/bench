# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Structural modeling to deliver `walls_with_openings` by calibrating drawing fragments, assembling plans, processing axes, and cutting openings in sequence.

## Possible Strategies
1. Calibrate missing drawing fragments
2. Assemble plan from fragments
3. Process wall axes and room boundaries
4. Extrude walls from footprints
5. Resolve door positions
6. Cut openings in wall solids

## Retrieved Lessons
- Workflow requires both east and west calibration data (dependency-fp03-r04)
- Must cut openings after wall extrusion (dependency-fp03-r17)
- Final deliverable requires both floor slabs and opened walls (dependency-fp03-r19)

## Execution Checklist
1. Check inventory for east_metric (if missing, calibrate_east_sheet)
2. Stitch source_sheets into assembled_plan (stitch_sheets)
3. Extract wall_axes from assembled_plan (extract_wall_axes)
4. Split axes at intersections (split_intersections)
5. Trace rooms to get room_boundaries (trace_rooms)
6. Build wall_footprints from room_boundaries (build_wall_footprints)
7. Extrude walls to create wall_solids (extrude_walls)
8. Resolve door positions using room_boundaries (resolve_door_positions)
9. Cut openings in wall_solids (cut_openings)
10. Verify walls_with_openings in inventory before publishing

## Cautions
- Do not repeat completed operations (check inventory first)
- Ensure both east and west calibration data are available
- Verify door positions align with openings after cutting
- Publishing requires walls_with_openings in confirmed inventory

Current observations and environment feedback always override this skill.