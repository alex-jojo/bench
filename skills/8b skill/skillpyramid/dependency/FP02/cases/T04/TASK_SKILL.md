# Assemble Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding wall network geometry, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. Extrude wall_network to create full-height wall solids (wall_solids)
2. Resolve door positions using the wall_network geometry
3. Cut openings in wall_solids using resolved door positions
4. Verify all required outputs are available before submission

## Retrieved Lessons
- **Extrusion Dependency**: wall_solids must be created before openings can be cut (dependency-fp02-r06)
- **Network Prerequisite**: wall_network is a required input for door position resolution (dependency-fp02-r12)
- **Sequential Processing**: Extrusion → door resolution → opening cuts must execute in order (sequential-floor-plan-assembly)

## Execution Checklist
1. **Extrude Wall Network**  
   - Input: wall_network (available in starting stock)  
   - Tool: extrude_walls  
   - Output: wall_solids  
   - Verify: Confirm wall_solids appears in available_outputs  

2. **Resolve Door Positions**  
   - Input: wall_network (starting stock)  
   - Tool: resolve_door_positions  
   - Output: door_positions  
   - Verify: Confirm door_positions appears in available_outputs  

3. **Cut Openings**  
   - Input: wall_solids (from step 1) + door_positions (from step 2)  
   - Tool: cut_openings  
   - Output: walls_with_openings  
   - Verify: Confirm walls_with_openings appears in available_outputs  

4. **Final Inspection**  
   - Tool: inspect  
   - Verify:  
     - walls_with_openings is in available_outputs  
     - Remaining work_units ≥ 9 (12 - 3 used)  
     - Remaining calls ≥ 10 (14 - 4 used)  

5. **Submission**  
   - Tool: publish  
   - Condition: All required outputs confirmed in inventory  

## Cautions
- Missing wall_solids will block opening cuts (requires extrude_walls)  
- Door positions must be resolved before cutting openings  
- Inspect after each step to verify output availability  
- Work units and calls are limited - optimize step order to avoid resource exhaustion  
- Wall_network must be properly formed from starting stock (split_axes/weld_endpoints)  

Current observations and environment feedback always override this skill.