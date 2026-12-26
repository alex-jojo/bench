# Wall Opening Preparation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Model-construction task to deliver `walls_with_openings` by extruding walls from existing network data, resolving door positions, and cutting openings.  

## Possible Strategies  
1. Reuse the wall network from `starting_stock` to build wall footprints.  
2. Extrude walls to full height.  
3. Resolve door positions using model coordinates.  
4. Cut scheduled openings in wall solids to produce `walls_with_openings`.  
5. Submit via `publish` once the required output is confirmed.  

## Retrieved Lessons  
- **floor-plan-model-assembly-composition**: Confirms sequential execution of wall network creation, extrusion, door positioning, and cutting.  
- **wall-axis-network-construction**: Demonstrates how to construct connected wall networks from plan geometry.  
- **dependency-fp06-r14**: Shows wall network reuse patterns for model assembly.  
- **dependency-fp06-r04**: Highlights the critical path `wall_network → extrude_walls → cut_openings` for `walls_with_openings`.  

## Execution Checklist  
1. **Build wall footprints** using `build_wall_footprints` to create `wall_footprints` from the existing `wall_network` in `starting_stock`.  
2. **Extrude walls** to full height using `extrude_walls`, producing `wall_solids`.  
3. **Resolve door positions** using `resolve_door_positions`, producing `door_positions`.  
4. **Cut openings** in wall solids using `cut_openings`, producing `walls_with_openings`.  
5. **Publish** the result via `publish` only after confirming `walls_with_openings` is in the inventory.  

## Cautions  
- Ensure `wall_network` is valid before executing `build_wall_footprints`.  
- Verify `door_positions` align with model coordinates before cutting.  
- Confirm `wall_solids` are generated before attempting `cut_openings`.  
- Repeating any step (e.g., re-running `extrude_walls`) will void the order.  
- `publish` is blocked until `walls_with_openings` is confirmed.  

Current observations and environment feedback always override this skill.