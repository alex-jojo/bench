# Resolve Door Positions in Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve scheduled door positions in model coordinates for a floor-plan deliverable, ensuring dependencies like wall network construction are completed.  

## Possible Strategies  
1. Calibrate drawing fragments (east/west sheets) to align geometry.  
2. Stitch fragments into an assembled plan.  
3. Extract and process wall axes to form a connected wall network.  
4. Use the wall network to resolve door positions in model coordinates.  

## Retrieved Lessons  
- **dependency-fp06-r13**: Resolving door positions requires a complete wall network (via `weld_endpoints`) and full-height wall solids (`extrude_walls`).  
- **floor-plan-model-assembly-composition**: Door positioning must follow wall-axis processing and precede `cut_openings`.  
- **dependency-fp06-r09**: `door_positions` alone does not satisfy deliverables; `cut_openings` may be required for full model completeness.  

## Execution Checklist  
1. **Calibrate drawing fragments**:  
   - Use `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.  
   - Confirm both metrics are in inventory.  

2. **Stitch fragments**:  
   - Run `stitch_sheets` to produce `assembled_plan`.  
   - Verify `assembled_plan` is confirmed.  

3. **Extract and process wall axes**:  
   - Execute `extract_wall_axes` to produce `wall_axes`.  
   - Run `split_intersections` to produce `split_axes`.  
   - Use `weld_endpoints` to generate `wall_network`.  
   - Confirm `wall_network` is in inventory.  

4. **Generate wall solids**:  
   - Run `extrude_walls` to produce `wall_solids`.  

5. **Resolve door positions**:  
   - Execute `resolve_door_positions` to produce `door_positions`.  
   - Confirm `door_positions` is in inventory.  

6. **Publish if required**:  
   - If the deliverable requires `door_positions` alone, use `publish` (ensure no missing dependencies).  

## Cautions  
- **Wall network prerequisite**: `resolve_door_positions` must execute after `wall_network` is confirmed.  
- **Avoid redundant calibration**: If `metric_mosaic` or `assembled_plan` is already in starting_stock, skip calibration steps.  
- **Inventory verification**: Before `publish`, confirm `door_positions` is present and all prior steps are completed.  
- **Single-use processing**: Repeating steps like `calibrate_east_sheet` or `stitch_sheets` will void the work order.  

Current observations and environment feedback always override this skill.