# Resolve Door Positions in Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `door_positions` by locating scheduled openings in model coordinates using an assembled floor plan and calibrated geometry.  

## Possible Strategies  
1. Confirm `assembled_plan` and `metric_mosaic` are present in starting_stock.  
2. Execute `resolve_door_positions` to generate `door_positions`.  
3. Submit via `publish` once `door_positions` is confirmed in inventory.  

## Retrieved Lessons  
- **floor-plan-model-assembly-composition**: Door positioning is a sequential step in model assembly, requiring calibrated geometry.  
- **dependency-fp06-r09**: `resolve_door_positions` must precede `cut_openings` but can be standalone if only door coordinates are required.  

## Execution Checklist  
- [ ] Use `inspect` to confirm `assembled_plan` and `metric_mosaic` are in the current inventory (from starting_stock).  
- [ ] Execute `resolve_door_positions` to produce `door_positions`.  
- [ ] Verify `door_positions` appears in the confirmed inventory.  
- [ ] Use `publish` to submit the deliverable.  

## Cautions  
- Ensure `assembled_plan` contains calibrated geometry; if not, `calibrate_mosaic` or fragment calibration may be required.  
- Avoid repeating steps like `extrude_walls` or `cut_openings` unless explicitly needed for door positioning accuracy.  
- If `resolve_door_positions` fails, inspect for missing dependencies (e.g., unregistered wall axes or uncalibrated metrics).  

Current observations and environment feedback always override this skill.