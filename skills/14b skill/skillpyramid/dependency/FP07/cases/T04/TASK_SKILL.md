# Wall Openings Processing Pipeline  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver walls_with_openings by extruding wall solids, resolving door positions, and cutting openings in a single-use workflow that reuses pre-processed wall network data.  

## Possible Strategies  
1. Reuse pre-validated wall_network from starting_stock to generate full-height wall_solids  
2. Resolve door positions using model coordinates before cutting openings  
3. Cut openings in wall_solids to produce walls_with_openings  
4. Submit via publish when required output is confirmed  

## Retrieved Lessons  
- **wall-network-and-room-boundary-processing-pipeline**: Confirms wall_network is foundational for structural operations  
- **dependency-fp07-r06**: Validates the sequence extrude_walls → resolve_door_positions → cut_openings  
- **dependency-fp07-r10**: Demonstrates door positioning must precede opening cuts  

## Execution Checklist  
1. Confirm wall_network is present in starting_stock (already available)  
2. Execute `extrude_walls` to generate wall_solids (requires wall_network)  
3. Execute `resolve_door_positions` to locate openings in model coordinates  
4. Execute `cut_openings` using wall_solids and door_positions to produce walls_with_openings  
5. Use `publish` when walls_with_openings is confirmed in inventory  

## Cautions  
- Do not reprocess wall_network if already validated in starting_stock  
- Ensure door_positions are resolved before cutting openings (single-use processing)  
- Verify extrude_walls parameters match plan requirements  
- Avoid repeating operations that would void the candidate (e.g., re-extruding walls)  

Current observations and environment feedback always override this skill.