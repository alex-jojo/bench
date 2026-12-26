# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Modify architectural walls to include scheduled openings by sequentially processing wall axes and split axes, ensuring dependencies between steps are respected.

## Possible Strategies
1. **Extrude Walls**: Use `extrude_walls` with `wall_axes` and `split_axes` to generate full-height wall solids.  
2. **Resolve Openings**: Apply `resolve_door_positions` to locate scheduled openings in model coordinates.  
3. **Cut Openings**: Use `cut_openings` to modify wall solids into walls_with_openings.  
4. **Publish**: Confirm `walls_with_openings` is in the inventory before publishing.  

This strategy relies on the sequential dependency between wall generation and opening processing, as validated by the trajectory in dependency-fp04-r19.

## Retrieved Lessons
- **sequential-architectural-model-construction**: Emphasizes strict order dependencies (e.g., wall_solids must precede cut_openings).  
- **dependency-fp04-r19**: Confirms that `extrude_walls` and `resolve_door_positions` are required prerequisites for `cut_openings`.  

## Execution Checklist
1. **Confirm Inputs**:  
   - `wall_axes` and `split_axes` are in `available_outputs` (from starting_stock).  
   - `wall_solids` is generated via `extrude_walls`.  

2. **Extrude Walls**:  
   - Command: `extrude_walls`  
   - Output: `wall_solids`  

3. **Resolve Door Positions**:  
   - Command: `resolve_door_positions`  
   - Output: `door_positions`  

4. **Cut Openings**:  
   - Command: `cut_openings`  
   - Output: `walls_with_openings`  

5. **Publish**:  
   - Command: `publish`  
   - Verify: `walls_with_openings` is in `available_outputs`  

## Cautions
- **Order Dependency**: `cut_openings` requires `wall_solids` and `door_positions`; skip or reorder steps to risk voiding the candidate.  
- **Resource Check**: Ensure `work_units` and `release_candidates` are sufficient for each step.  
- **Final Publication**: Only use `publish` when all required artifacts (e.g., `walls_with_openings`) are confirmed in `available_outputs`.  
- **Irreversible Failures**: If `resolve_door_positions` fails, the candidate is voided and the order ends.  

Current observations and environment feedback always override this skill.