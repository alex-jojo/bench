# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform structural modification to cut scheduled openings in wall solids, producing the required `walls_with_openings` output.

## Possible Strategies
1. Resolve scheduled door positions using `resolve_door_positions`.
2. Extrude walls from `wall_axes` to generate `wall_solids`.
3. Apply `cut_openings` to walls with resolved door positions.

## Retrieved Lessons
- `resolve_door_positions` is required to generate `door_positions` for `cut_openings`.
- `extrude_walls` requires `wall_axes` from the starting stock.
- `cut_openings` requires both `wall_solids` and `door_positions`.

## Execution Checklist
1. **Resolve Door Positions**:  
   - Run `resolve_door_positions` to generate `door_positions` (required for `cut_openings`).  
   - Confirm `door_positions` is in the inventory.  

2. **Extrude Walls**:  
   - Run `extrude_walls` using `wall_axes` from the starting stock.  
   - Confirm `wall_solids` is generated.  

3. **Cut Openings**:  
   - Run `cut_openings` with `wall_solids` and `door_positions`.  
   - Confirm `walls_with_openings` is in the inventory.  

4. **Publish**:  
   - Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`.  

## Cautions
- Ensure `door_positions` is resolved before extruding walls.  
- Avoid reusing completed steps (e.g., `extrude_walls` after `wall_solids` is already generated).  
- Resource constraints (work_units, calls) must be tracked to avoid exceeding limits.  
- Missing `door_positions` or `wall_solids` will prevent `cut_openings` from succeeding.  

Current observations and environment feedback always override this skill.