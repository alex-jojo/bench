# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the required output 'walls_with_openings' by cutting scheduled openings in wall solids, ensuring all prerequisites are met before publication.

## Possible Strategies
1. Verify availability of 'wall_solids' and 'door_positions' (inputs for 'cut_openings').  
2. Execute 'cut_openings' to produce 'walls_with_openings'.  
3. Confirm 'walls_with_openings' is in the inventory before calling 'publish'.  

## Retrieved Lessons
- **dependency-fp01-r04**: Ensure 'cut_openings' is executed when 'wall_solids' and 'door_positions' are available.  
- **dependency-fp01-r01**: 'resolve_door_positions' requires 'wall_network' and 'assembled_plan' to map openings to model coordinates.  

## Execution Checklist
1. **Inspect inventory**: Confirm 'wall_solids' and 'door_positions' are present (required inputs for 'cut_openings').  
2. **Call 'cut_openings'**: If inputs are available, execute this tool to generate 'walls_with_openings'.  
3. **Verify output**: Ensure 'walls_with_openings' is in the confirmed inventory.  
4. **Publish**: Use the 'publish' tool only when all required outputs are confirmed.  

## Cautions
- Do not repeat 'cut_openings' if it has already been executed (single-use processing).  
- Ensure 'door_positions' is derived from 'resolve_door_positions', which depends on 'wall_network' and 'assembled_plan'.  
- If 'walls_with_openings' is missing, the 'publish' tool will fail unless the step is completed.  

Current observations and environment feedback always override this skill.