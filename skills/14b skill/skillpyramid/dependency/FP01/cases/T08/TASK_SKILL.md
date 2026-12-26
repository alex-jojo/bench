# Room Floor Slab Delivery  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate floor slabs (`floor_slabs`) for enclosed rooms by completing plan calibration, axis processing, and room boundary detection using source_sheets as starting stock.  

## Possible Strategies  
1. Calibrate drawing fragments to establish measurement consistency  
2. Assemble the complete plan layout by stitching and aligning fragments  
3. Process wall axes and create a connected wall network  
4. Identify room boundaries through spatial analysis  
5. Use validated room boundaries to generate floor slabs  

## Retrieved Lessons  
- **Plan calibration is mandatory**: Both east and west fragments must be calibrated (`calibrate_east_sheet`, `calibrate_west_sheet`) to ensure measurement consistency before plan assembly  
- **Plan preparation is sequential**: Must execute stitching → calibration → axis extraction → splitting → welding → room tracing in order  
- **Room boundaries are prerequisites**: `trace_rooms` must complete successfully before executing `build_floor_slabs`  

## Execution Checklist  
1. **Stitch drawing fragments**: Use `stitch_sheets` to register source_sheets in a common frame → produces `assembled_plan`  
2. **Calibrate fragments**:  
   - Execute `calibrate_east_sheet` → produces `east_metric`  
   - Execute `calibrate_west_sheet` → produces `west_metric`  
3. **Extract and process axes**:  
   - Use `extract_wall_axes` on `assembled_plan` → produces `wall_axes`  
   - Use `split_intersections` to split axes at crossings → produces `split_axes`  
4. **Build wall network**:  
   - Use `weld_endpoints` to join coincident endpoints → produces `wall_network`  
5. **Identify room boundaries**:  
   - Use `trace_rooms` on `wall_network` → produces `room_boundaries`  
6. **Generate floor slabs**:  
   - Use `build_floor_slabs` with `room_boundaries` as input → produces `floor_slabs`  
7. **Submit deliverable**:  
   - Confirm `floor_slabs` in inventory  
   - Use `publish` to export deliverable and end work order  

## Cautions  
- **Plan calibration must complete first**: Cannot proceed to slab generation without validated `east_metric` and `west_metric`  
- **No repeated processing**: Repeating completed operations (e.g., `stitch_sheets`) voids the work order  
- **Room boundaries must be valid**: `trace_rooms` must successfully identify enclosed rooms before slab generation  
- **Submission requires exact match**: Only use `publish` when `floor_slabs` is confirmed in inventory with no missing dependencies  

Current observations and environment feedback always override this skill.