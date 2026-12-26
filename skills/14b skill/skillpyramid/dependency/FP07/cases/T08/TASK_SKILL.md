# Room Floor Slab Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate floor slabs for enclosed rooms by processing source sheets through a standardized pipeline involving calibration, assembly, wall network construction, and room boundary identification.

## Possible Strategies
1. Calibrate east and west drawing fragments to create a unified metric reference
2. Stitch fragments into a complete assembled plan
3. Extract wall axes and process them through a standardized wall network pipeline
4. Identify room boundaries from the processed wall network
5. Use room boundaries as input for floor slab generation
6. Confirm output presence before final publication

## Retrieved Lessons
- The wall-network-and-room-boundary-processing-pipeline provides a standardized sequence for converting wall axes into room boundaries through split_intersections, weld_endpoints, build_wall_footprints, and trace_rooms operations
- Floor slab generation requires room_boundaries as input, which must be processed through the shared pipeline
- Calibration of source sheets (east_metric/west_metric) is prerequisite for assembling a complete plan

## Execution Checklist
1. Verify source_sheets availability in starting_stock
2. Calibrate east fragment using calibrate_east_sheet
3. Calibrate west fragment using calibrate_west_sheet
4. Stitch fragments into assembled_plan using stitch_sheets
5. Extract wall axes across the plan using extract_wall_axes
6. Split wall axes at intersections using split_intersections
7. Join coincident endpoints into wall network using weld_endpoints
8. Construct wall footprints using build_wall_footprints
9. Identify enclosed rooms and boundaries using trace_rooms
10. Build floor slabs using build_floor_slabs with room_boundaries as input
11. Confirm floor_slabs presence in inventory
12. Execute publish when all required artifacts are confirmed

## Cautions
- Cannot reuse completed operations that produce listed outputs (single-use processing)
- Must ensure wall_axes and assembled_plan are available before starting the wall network pipeline
- Limited work units (12) require efficient sequencing of operations
- Must avoid repeating operations already completed in episode_completed_operations
- Publication should only occur when floor_slabs is confirmed in inventory

Current observations and environment feedback always override this skill.