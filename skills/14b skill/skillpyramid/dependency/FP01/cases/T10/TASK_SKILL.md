# Resolve Door Positions Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Coordinate-resolution task to generate `door_positions` from a supplied drawing with source sheets.  

## Possible Strategies  
1. **Direct Resolution**: If `door_positions` is already in inventory, submit directly.  
2. **Full Workflow**: If `door_positions` is missing, assemble the drawing, process wall axes, and resolve door positions in sequence.  

## Retrieved Lessons  
- **dependency-fp01-r07**: `resolve_door_positions` must be executed after wall axes (`split_axes`) or assembled plan (`assembled_plan`) are available.  
- **dependency-fp01-r13**: `resolve_door_positions` depends on a completed `wall_network`, which requires `extract_wall_axes`, `split_intersections`, and `weld_endpoints`.  

## Execution Checklist  
1. **Verify Inventory**: Use `inspect` to confirm if `door_positions` is already in `available_outputs`.  
2. **Assemble Drawing**: If missing, run `stitch_sheets` to combine source sheets into `assembled_plan`.  
3. **Process Wall Axes**:  
   - Run `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`.  
4. **Resolve Door Positions**: Execute `resolve_door_positions` to produce `door_positions`.  
5. **Confirm Output**: Ensure `door_positions` is in inventory before calling `publish`.  

## Cautions  
- **Prerequisites Required**: `resolve_door_positions` cannot be called without a completed `wall_network` or `assembled_plan`.  
- **Single Use**: Repeating `resolve_door_positions` or using incomplete inputs voids the order.  
- **Inventory Checks**: Always confirm `door_positions` is present before submission to avoid publication rejection.  

Current observations and environment feedback always override this skill.