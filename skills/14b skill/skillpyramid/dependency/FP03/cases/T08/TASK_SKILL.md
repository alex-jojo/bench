# Room Floor Slab Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling task to deliver floor slabs for enclosed rooms by processing drawing fragments through calibration, stitching, axis extraction, and room boundary tracing.

## Possible Strategies
Process source_sheets through calibration and stitching to create an assembled plan, extract and process wall axes to form a wall network, then generate floor slabs based on identified room enclosures.

## Retrieved Lessons
- **dependency-fp03-r20**: Establishes that floor_slabs require room_boundaries as prerequisites
- **calibrate-stitch-process-axes-trace-build**: Defines the core sequence of calibration, stitching, axis processing, and room tracing
- **dependency-fp03-r01**: Emphasizes that calibration of drawing fragments is a mandatory prerequisite

## Execution Checklist
1. Verify source_sheets are available in starting_stock
2. Calibrate east fragment (calibrate_east_sheet) to produce east_metric
3. Calibrate west fragment (calibrate_west_sheet) to produce west_metric
4. Stitch fragments into assembled_plan (stitch_sheets)
5. Extract wall axes from assembled_plan (extract_wall_axes)
6. Split axes at intersections (split_intersections)
7. Weld endpoints into wall network (weld_endpoints)
8. Trace enclosed rooms to define room_boundaries (trace_rooms)
9. Build floor slabs using room boundaries (build_floor_slabs)
10. Confirm floor_slabs in inventory
11. Execute publish when all required artifacts are confirmed

## Cautions
- Processing order is critical - repeating operations voids the candidate
- Must verify all prerequisites (calibration, stitching, axis processing) before attempting floor slab generation
- Resource constraints (12 work units) require efficient operation sequencing
- Cannot reuse operations that have already been completed
- Must ensure wall_network and room_boundaries are present before building floor_slabs

Current observations and environment feedback always override this skill.