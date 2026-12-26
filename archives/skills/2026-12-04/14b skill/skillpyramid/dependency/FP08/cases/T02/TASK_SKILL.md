# Resolve Door Position Model  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `door_positions` for a floor-plan model by leveraging preprocessed wall network and split axes data.  

## Possible Strategies  
1. Confirm `wall_network` and `split_axes` are available in starting_stock.  
2. Execute `resolve_door_positions` to map scheduled openings to model coordinates.  
3. Verify `door_positions` is in inventory.  
4. Submit via `publish` tool once deliverable is confirmed.  

## Retrieved Lessons  
- **assemble-complete-floor-plan-model**: Workflow context shows `resolve_door_positions` is a critical step for door-coordinate alignment, typically preceded by wall-network processing.  
- **dependency-fp08-r01**: Confirms `resolve_door_positions` requires calibrated geometry (via `calibrate_mosaic`) and structural axes (`split_axes`, `wall_axes`).  
- **dependency-fp08-r14**: Emphasizes that `resolve_door_positions` must precede `cut_openings`, though this step is not needed here.  

## Execution Checklist  
- [ ] Confirm `wall_network` and `split_axes` are in starting_stock (already present per task context).  
- [ ] Execute `resolve_door_positions` (available in action_space) to generate `door_positions`.  
- [ ] Verify `door_positions` appears in `available_outputs` via `inspect` (if needed).  
- [ ] Use `publish` (available in action_space) to submit deliverable once `door_positions` is confirmed.  

## Cautions  
- Ensure `wall_network` and `split_axes` are fully processed before running `resolve_door_positions`.  
- Avoid redundant steps like `extrude_walls` or `cut_openings` if not required for the final deliverable.  
- If `door_positions` is already in inventory, skip `resolve_door_positions` to conserve work units and calls.  

Current observations and environment feedback always override this skill.