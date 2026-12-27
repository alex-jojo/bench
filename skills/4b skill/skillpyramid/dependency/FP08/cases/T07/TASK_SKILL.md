# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut, leveraging existing plan fragments and required processing steps.

## Possible Strategies
1. **Extract wall axes** from the assembled plan to establish spatial framework.  
2. **Extrude walls** to generate full-height wall solids.  
3. **Resolve door positions** to locate scheduled openings in model coordinates.  
4. **Cut openings** in the wall solids to integrate door placements.  
5. **Publish** the final deliverable once all artifacts are confirmed.

## Retrieved Lessons
- **extract_wall_axes**: Establishes spatial framework for wall positioning.  
- **extrude_walls**: Generates wall solids needed for cutting openings.  
- **resolve_door_positions**: Locates scheduled openings in model coordinates.  
- **cut_openings**: Produces the required output `walls_with_openings`.  

## Execution Checklist
- **Check inventory**: Confirm `assembled_plan` and `source_sheets` are available.  
- **Extract wall axes**: If `wall_axes` are missing, call `extract_wall_axes`.  
- **Extrude walls**: If `wall_solids` are not present, execute `extrude_walls`.  
- **Resolve door positions**: If `door_positions` are absent, use `resolve_door_positions`.  
- **Cut openings**: Apply `cut_openings` to walls with openings.  
- **Publish**: Only call `publish` when `walls_with_openings` is confirmed in `available_outputs`.  

## Cautions
- Ensure `wall_solids` are generated if not present in starting stock.  
- Verify `door_positions` align with plan data before cutting.  
- Avoid redundant steps (e.g., reusing `cut_openings` after `walls_with_openings` is already confirmed).  
- Use `inspect` to confirm inventory state before proceeding.  

Current observations and environment feedback always override this skill.