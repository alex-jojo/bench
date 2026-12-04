# Wall-Opening-Assembly-Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate `walls_with_openings` by extruding wall networks into solids and cutting scheduled openings, following dependencies from provided floor-plan data.  

## Possible Strategies  
1. **Extrude walls** from `wall_network` to create `wall_solids`.  
2. **Resolve door positions** to align openings with model coordinates.  
3. **Cut openings** in `wall_solids` using `door_positions` to produce `walls_with_openings`.  
4. **Publish** when deliverable is confirmed.  

## Retrieved Lessons  
- **wall-component-assembly-sequence**: Confirms that `extrude_walls` must precede `cut_openings` to ensure wall solids are available for modification.  
- **dependency-fp10-r18**: Highlights that `resolve_door_positions` must occur before `cut_openings` to align openings with model coordinates.  
- **dependency-fp10-r12**: Demonstrates that `build_wall_footprints` is unnecessary if `wall_network` is already present in starting_stock.  

## Execution Checklist  
1. **Verify prerequisites**: Ensure `wall_network` is in starting_stock (confirmed).  
2. **Extrude walls**: Use `extrude_walls` to generate `wall_solids` from `wall_network`.  
3. **Resolve door positions**: Execute `resolve_door_positions` to produce `door_positions` (required for `cut_openings`).  
4. **Cut openings**: Apply `cut_openings` using `wall_solids` and `door_positions` to yield `walls_with_openings`.  
5. **Confirm deliverable**: Use `inspect` to verify `walls_with_openings` is in confirmed inventory.  
6. **Publish**: Submit via `publish` tool when all requirements are met.  

## Cautions  
- Do not attempt `cut_openings` without prior `resolve_door_positions` (missing `door_positions` will void the candidate).  
- Avoid redundant operations (e.g., `build_wall_footprints` is unnecessary if `wall_network` is already present).  
- Ensure `extrude_walls` is executed before `cut_openings` to guarantee `wall_solids` availability.  
- If `wall_solids` or `door_positions` are missing, the candidate will be voided.  

Current observations and environment feedback always override this skill.