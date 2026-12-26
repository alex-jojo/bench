# Resolve Door Positions for Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `door_positions` artifact required for publication by resolving scheduled openings in a calibrated floor-plan model.  

## Possible Strategies  
1. Calibrate source drawing fragments (east/west sheets) to establish metric references.  
2. Stitch fragments into a unified plan.  
3. Process wall axes and network geometry to define room boundaries.  
4. Resolve door positions using model-coordinate-aware operations.  

## Retrieved Lessons  
- **dependency-fp03-r15**: `resolve_door_positions` is the **only producer** of `door_positions` and must be executed before publication.  
- **dependency-fp03-r11**: Requires `wall_network` and `room_boundaries` as prerequisites for accurate positioning.  
- **dependency-fp03-r14**: Confirms that `assembled_plan` and `split_axes` must be pre-existing in starting_stock.  

## Execution Checklist  
1. **Calibrate source fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
2. **Assemble plan**:  
   - Use `stitch_sheets` to combine fragments into `assembled_plan`.  
3. **Extract and process axes**:  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
4. **Trace room boundaries**:  
   - Use [reuse skill: trace-rooms-for-room-boundaries] to produce `room_boundaries`.  
5. **Resolve door positions**:  
   - Execute `resolve_door_positions` to generate `door_positions`.  
6. **Verify inventory**:  
   - Confirm `door_positions` is present in available_outputs.  
7. **Publish**:  
   - Use `publish` only when `door_positions` is confirmed.  

## Cautions  
- Avoid repeating calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) as they void the candidate.  
- Ensure `wall_network` is complete before tracing rooms.  
- Respect work unit limits (12 available); prioritize steps that directly contribute to `door_positions`.  
- Do not assume `assembled_plan` or `split_axes` are pre-existing unless explicitly stated in starting_stock.  

Current observations and environment feedback always override this skill.