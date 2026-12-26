# Resolve Door Positions from Wall Network  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates for a floor-plan task using an already-generated wall network  

## Possible Strategies  
Leverage pre-existing wall network and split axes to map door positions through coordinate alignment with the assembled plan. Prioritize direct execution of `resolve_door_positions` after confirming wall network integrity.  

## Retrieved Lessons  
- **dependency-fp08-r07** confirms `resolve_door_positions` must follow wall network generation and is the only method to produce `door_positions`.  
- **dependency-fp08-r14** emphasizes that door positioning depends on valid wall network and split axes data.  
- **dependency-fp08-r03** shows coordinate-based output patterns require validated wall network prerequisites.  

## Execution Checklist  
1. **Confirm prerequisites**: Ensure `wall_network` and `split_axes` are in confirmed inventory (from starting_stock).  
2. **Execute resolve_door_positions**: Call `resolve_door_positions` to generate `door_positions` (no other tool produces this output).  
3. **Verify completion**: Confirm `door_positions` appears in available_outputs before using `publish`.  

## Cautions  
- Requires valid `wall_network` (already in starting_stock for this task).  
- Avoid redundant calls if `door_positions` already exists in inventory.  
- Do not skip `resolve_door_positions`—no alternative tool generates this output.  

Current observations and environment feedback always override this skill.