# Cut Openings After Extrusion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce walls_with_openings by extruding walls, resolving door positions, and cutting openings in wall solids.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from plan data using `extrude_walls`.  
2. **Resolve Door Positions**: Locate scheduled openings in model coordinates using `resolve_door_positions`.  
3. **Cut Openings**: Apply resolved door positions to wall solids to produce `walls_with_openings`.  

## Retrieved Lessons
- **Extrusion First**: `cut_openings` requires `wall_solids` (from `extrude_walls`) as input. Missing this step invalidates the deliverable (dependency-fp08-r17).  
- **Sequential Dependency**: `resolve_door_positions` must precede `cut_openings` to provide accurate opening coordinates (dependency-fp08-r05).  
- **Inventory Completeness**: `publish` requires `walls_with_openings` and all intermediate outputs (e.g., `assembled_plan`, `wall_solids`) from starting_stock (complete-model-assembly-chain).  

## Execution Checklist
1. **Check Starting Stock**: Confirm `assembled_plan` is available (required for alignment).  
2. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` if not already present.  
3. **Resolve Door Positions**: Execute `resolve_door_positions` to produce `door_positions`.  
4. **Cut Openings**: Apply `cut_openings` with `wall_solids` and `door_positions` to create `walls_with_openings`.  
5. **Verify Inventory**: Ensure `walls_with_openings` is in `available_outputs` before using `publish`.  

## Cautions
- **Missing Prerequisites**: If `wall_solids` or `door_positions` are absent, the deliverable will fail.  
- **Starting Stock Dependency**: This skill assumes `assembled_plan` is in starting_stock; calibrate tools may be required otherwise.  
- **No Parallelization**: Critical steps like `resolve_door_positions` and `cut_openings` must execute sequentially.  

Current observations and environment feedback always override this skill.