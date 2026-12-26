# Resolve Door Positions in Model Coordinates  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Coordinate resolution from structured architectural plans to deliver `door_positions` as a required output.  

## Possible Strategies  
1. Confirm availability of wall network (`wall_network`) and calibrated axes data (`split_axes`) from starting_stock.  
2. Execute `resolve_door_positions` to generate `door_positions`.  
3. Verify `door_positions` is in confirmed inventory before submission.  

## Retrieved Lessons  
- **dependency-fp04-r13**: `resolve_door_positions` is mandatory for `door_positions` output; skipping it causes publication rejection.  
- **floor-plan-model-assembly-schema**: `resolve_door_positions` depends on `wall_solids` (from `extrude_walls`) and `room_boundaries` (from `trace_rooms`).  
- **dependency-fp04-r16**: `door_positions` must precede `cut_openings` and be present before `publish`.  

## Execution Checklist  
1. **Inspect inventory** to confirm `wall_network` and `split_axes` are available (from starting_stock).  
2. **Execute `resolve_door_positions`** to produce `door_positions`.  
   - This step is required; no alternative tools produce `door_positions`.  
3. **Verify `door_positions`** is in confirmed inventory.  
4. **Publish** using the `publish` tool only when `door_positions` is confirmed.  

## Cautions  
- Do not skip `resolve_door_positions`; no other tool produces `door_positions`.  
- Ensure `wall_network` and `split_axes` are fully processed before resolution.  
- Avoid reusing uncalibrated metrics or incomplete wall data.  
- If `door_positions` is missing after execution, inspect for missing dependencies like `wall_solids` or `room_boundaries`.  

Current observations and environment feedback always override this skill.