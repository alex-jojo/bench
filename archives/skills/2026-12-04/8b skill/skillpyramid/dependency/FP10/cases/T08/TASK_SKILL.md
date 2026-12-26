# Floor Slab Delivery for Enclosed Rooms

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver floor slabs for every enclosed room by tracing room boundaries and constructing slabs based on architectural plans.

## Possible Strategies
1. Form a wall network using `weld_endpoints` and `split_intersections`  
2. Extract wall axes with `extract_wall_axes`  
3. Trace room boundaries via `trace_rooms`  
4. Construct floor slabs using `build_floor_slabs`  
5. Validate inventory before final submission  

## Retrieved Lessons
- **dependency-fp10-r04**: Floor slabs require room boundaries as input; `build_floor_slabs` must execute after `trace_rooms`  
- **floor-plan-construction-workflow**: Wall network formation (`weld_endpoints`, `split_intersections`) is prerequisite for room boundary detection  
- **dependency-fp10-r11**: Direct floor slab construction from room data is valid when `room_boundaries` is available  

## Execution Checklist
1. **Inspect Initial Inventory**:  
   - Confirm `source_sheets` is available (starting_stock)  
   - Check for existing `room_boundaries` or `floor_slabs`  

2. **Form Wall Network**:  
   - Execute `weld_endpoints` to join coincident endpoints  
   - Run `split_intersections` to divide axes at crossings  

3. **Extract Wall Axes**:  
   - Use `extract_wall_axes` to derive axis lines across the plan  

4. **Trace Enclosed Rooms**:  
   - Apply `trace_rooms` to identify room boundaries from wall network  

5. **Construct Floor Slabs**:  
   - Run `build_floor_slabs` using `room_boundaries` as input  

6. **Final Validation**:  
   - Inspect to confirm `floor_slabs` is in inventory  
   - Ensure all required outputs (e.g., `room_boundaries`) are present  

7. **Submit Deliverable**:  
   - Execute `publish` only when `floor_slabs` is confirmed in inventory  

## Cautions
- Assumes `source_sheets` are properly calibrated (may require `calibrate_east_sheet`/`calibrate_west_sheet` if misaligned)  
- Cannot omit `trace_rooms` or `weld_endpoints` due to dependency chains  
- Verify `floor_slabs` is the sole required output before submission (no extra steps needed for walls/openings)  
- Resource constraints: 12 work units available for processing  
Current observations and environment feedback always override this skill.