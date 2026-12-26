# Enclosed Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural floor plan generation focused on delivering floor slabs for enclosed rooms using source sheets as input.

## Possible Strategies
1. Calibrate drawing fragments (east/west sheets) and assemble them into a unified plan
2. Build wall footprints from source sheets
3. Extract and process wall axes to form continuous wall networks
4. Trace room boundaries from wall networks
5. Construct floor slabs based on room boundaries

## Retrieved Lessons
- **dependency-fp02-r02**: Confirmed that `room_boundaries` is a required prerequisite for `build_floor_slabs`
- **dependency-fp02-r15**: Validated that `build_floor_slabs` must be executed after `extrude-walls-cut-openings-sequence` if walls_with_openings are needed
- **dependency-fp02-r11**: Demonstrated the necessity of wall-axis processing (`extract_wall_axes` → `split_intersections` → `weld_endpoints`) before room tracing

## Execution Checklist
1. [inspect] Verify starting_stock contains source_sheets
2. [calibrate_east_sheet] Process east fragment
3. [calibrate_west_sheet] Process west fragment
4. [stitch_sheets] Register fragments in common frame
5. [build_wall_footprints] Construct wall footprints from source sheets
6. [extract_wall_axes] Extract wall axes across the plan
7. [split_intersections] Split axes at crossings and junctions
8. [weld_endpoints] Join coincident endpoints into wall network
9. [trace_rooms] Identify enclosed rooms and their boundaries
10. [build_floor_slabs] Generate floor slabs using room boundaries
11. [publish] Export deliverable when floor_slabs is confirmed in inventory

## Cautions
- Avoid repeating calibration steps if source sheets are already processed
- Ensure wall footprints are built before slab generation
- Verify assembled_plan is complete before final submission
- Cannot reuse prior wall_solids (single-use constraint)
- Requires sufficient work units to complete all operations

Current observations and environment feedback always override this skill.