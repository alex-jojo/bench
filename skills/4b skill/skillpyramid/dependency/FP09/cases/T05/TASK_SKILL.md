# Walls with Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls and cutting scheduled openings using available axes and plan data.

## Possible Strategies
1. **Resolve Door Positions**: Use wall axes and split intersections to locate scheduled openings.  
2. **Extrude Walls**: Generate full-height wall solids from wall axes.  
3. **Cut Openings**: Modify wall solids to include door placements using resolved door positions.  

## Retrieved Lessons
- **sequential-floor-plan-modeling-workflow**: Ensures wall extrusion precedes opening cuts.  
- **floor-plan-modeling-sequence**: Validates that door positions are derived from wall networks.  
- **dependency-fp09-r14**: Confirms that `cut_openings` depends on `wall_solids` and `door_positions`.  

## Execution Checklist
1. **Check for Door Positions**:  
   - If `door_positions` is not in available_outputs, execute `resolve_door_positions` using `wall_network` (from `weld_endpoints`) and `split_axes`.  
2. **Generate Wall Solids**:  
   - If `wall_solids` is not present, use `extrude_walls` with `wall_axes` (from starting_stock).  
3. **Cut Scheduled Openings**:  
   - Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.  
4. **Confirm Output**:  
   - Verify `walls_with_openings` is in available_outputs before calling `publish`.  

## Cautions
- Ensure `wall_solids` are generated before cutting openings to avoid redundant processing.  
- Avoid recalibrating east/west sheets if `east_metric` and `west_metric` are already in starting_stock.  
- If `door_positions` is missing, validate that `resolve_door_positions` is executed with valid wall networks.  
- Do not repeat calibrations unless explicitly required by the task.  

Current observations and environment feedback always override this skill.