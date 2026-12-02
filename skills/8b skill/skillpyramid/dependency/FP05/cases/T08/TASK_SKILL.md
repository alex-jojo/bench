# Deliver Floor Slabs for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct floor slabs for every enclosed room by processing source sheets into room boundaries, wall footprints, and final slabs.

## Possible Strategies
1. **Stitch fragmented drawings** to create an assembled plan for geometric alignment.
2. **Extract and process wall axes** to form a coherent wall network.
3. **Trace room boundaries** to identify enclosed spaces.
4. **Build wall footprints** and **construct floor slabs** using room data.

## Retrieved Lessons
- **Critical Dependency**: `build_floor_slabs` is mandatory for deliverable completion (dependency-fp05-r03).  
- **Prerequisite Sequence**: Wall networks (`weld_endpoints`) and room boundaries (`trace_rooms`) are required before floor slabs (dependency-fp05-r12).  
- **Fragment Calibration**: Source sheets must be stitched and calibrated before wall processing (dependency-fp05-r02).  

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to combine source_sheets into `assembled_plan`.  
2. **Calibrate Fragments**: Execute `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric`/`west_metric`.  
3. **Extract Axes**: Run `extract_wall_axes` to generate `wall_axes`.  
4. **Split Intersections**: Use `split_intersections` to create `split_axes`.  
5. **Weld Endpoints**: Apply `weld_endpoints` to form `wall_network`.  
6. **Build Wall Footprints**: Execute `build_wall_footprints` to produce `wall_footprints`.  
7. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries`.  
8. **Build Floor Slabs**: Use `build_floor_slabs` to generate `floor_slabs`.  
9. **Verify Inventory**: Inspect `available_outputs` to confirm `floor_slabs` is present.  
10. **Publish**: Use `publish` to export the deliverable once all steps are complete.  

## Cautions
- **Fragmented Sheets**: If source_sheets are not stitched, wall axes extraction will fail.  
- **Missing Prerequisites**: Skipping `trace_rooms` or `build_wall_footprints` will prevent floor slab construction.  
- **Resource Limits**: The workflow consumes 5 work units for `build_floor_slabs`; ensure sufficient `work_units` (minimum 5).  
- **Calibration**: Avoid omitting `calibrate_east_sheet`/`calibrate_west_sheet` if metric alignment is required for walls.  

Current observations and environment feedback always override this skill.