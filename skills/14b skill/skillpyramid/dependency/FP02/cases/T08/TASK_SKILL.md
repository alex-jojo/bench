# Floor Slab Generation for Enclosed Rooms  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `floor_slabs` for every enclosed room from source sheets in a construction workflow.  

## Possible Strategies  
Process source sheets into a calibrated plan, identify room boundaries via wall networks, and generate floor slabs using room definitions. Key steps include calibration, plan assembly, wall-axis processing, room tracing, and slab generation.  

## Retrieved Lessons  
- **dependency-fp02-r05**: Delivering floor slabs requires processing enclosed rooms from source sheets.  
- **dependency-fp02-r11**: Floor slab generation depends on room boundary identification via wall-axis processing.  
- **dependency-fp02-r15**: Floor slabs must be generated after wall-opening operations (even if not directly required).  

## Execution Checklist  
1. **Calibrate source sheets**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Use `stitch_sheets` to register fragments into `assembled_plan`.  

2. **Extract and process wall axes**:  
   - Use `extract_wall_axes` on `assembled_plan` to produce `wall_axes`.  
   - Use `split_intersections` to resolve crossings, producing `split_axes`.  

3. **Form wall network**:  
   - Use `weld_endpoints` to join coincident endpoints, producing `wall_network`.  

4. **Identify room boundaries**:  
   - Use `trace_rooms` on `wall_network` to produce `room_boundaries`.  

5. **Generate floor slabs**:  
   - Use `build_floor_slabs` with `room_boundaries` to produce `floor_slabs`.  

6. **Verify deliverable completeness**:  
   - Confirm `floor_slabs` is in inventory.  
   - Use `publish` to submit the deliverable.  

## Cautions  
- Ensure source sheets are properly calibrated before assembly (`stitch_sheets` requires `east_metric` and `west_metric`).  
- Avoid repeating operations (e.g., re-running `calibrate_east_sheet` if `east_metric` already exists).  
- `build_floor_slabs` depends on `room_boundaries` and cannot proceed without it.  
- Publication fails if `floor_slabs` is missing, even if other artifacts are present.  

Current observations and environment feedback always override this skill.