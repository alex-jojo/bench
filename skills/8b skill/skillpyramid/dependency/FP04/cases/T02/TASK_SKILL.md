# Door Position Resolution from Split Axes  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Resolve door positions in model coordinates using pre-existing split axes and wall network data, avoiding full wall extrusion.  

## Possible Strategies  
1. Verify split_axes and wall_network are available from starting stock.  
2. Execute resolve_door_positions with split_axes and assembled_plan as inputs.  
3. Confirm door_positions is generated before publishing.  

## Retrieved Lessons  
- **resolve-door-positions-cut-openings-workflow**: Use split_axes instead of wall_solids to bypass extrusion, relying on pre-split axis data for door detection.  

## Execution Checklist  
- **Check split_axes availability**: Confirm split_axes is in available_outputs (starting stock includes it).  
- **Run resolve_door_positions**: Use split_axes and assembled_plan (from starting stock) as inputs.  
- **Validate door_positions**: Ensure door_positions appears in available_outputs after execution.  
- **Publish deliverable**: Use publish when door_positions is confirmed in inventory.  

## Cautions  
- Requires split_axes to be complete; incomplete axes may fail door detection.  
- Avoid using if wall_solids or door_positions already exist (prevents redundant processing).  
- Ensure assembled_plan is present for coordinate alignment.  

Current observations and environment feedback always override this skill.