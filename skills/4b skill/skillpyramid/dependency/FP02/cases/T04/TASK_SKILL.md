# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in wall solids to produce the required output `walls_with_openings` using the available wall network data and starting stock.

## Possible Strategies
1. **Extrude walls** from the available `wall_network` to generate full-height wall solids (`wall_solids`).  
2. **Resolve door positions** to map openings to model coordinates.  
3. **Cut openings** in the generated wall solids using the resolved positions.  
4. **Publish** the final output only when all required artifacts are confirmed in the inventory.

## Retrieved Lessons
- **Use `extrude_walls`** to generate wall_solids from `wall_network` (from `dependency-fp02-r14`).  
- **Resolve door positions** (`resolve_door_positions`) before cutting openings to ensure accurate placement (from `dependency-fp02-r14`).  
- **Sequence steps** strictly: extrude → resolve → cut (from `sequential-floor-wall-construction`).  
- **Publish** only when all required outputs (`walls_with_openings`, `door_positions`, etc.) are confirmed (from `dependency-fp02-r17`).  

## Execution Checklist
1. **Check inventory**: Confirm `wall_network` is available (from starting stock).  
2. **Extrude walls**: Use `extrude_walls` to generate `wall_solids` (single-use, no repeats).  
3. **Resolve door positions**: Use `resolve_door_positions` to produce `door_positions`.  
4. **Cut openings**: Use `cut_openings` with `door_positions` to generate `walls_with_openings`.  
5. **Publish**: Use `publish` only after all required outputs (`walls_with_openings`, `door_positions`, etc.) are confirmed in the inventory.  

## Cautions
- **Avoid reusing `extrude_walls`**: It is single-use and cannot be repeated.  
- **Ensure `door_positions` are resolved before cutting**: Skipping this step voids the candidate.  
- **Do not repeat steps**: Missing or redundant operations permanently void the candidate.  
- **Confirm all artifacts**: `walls_with_openings` must be the final confirmed output for `publish` to succeed.  

Current observations and environment feedback always override this skill.