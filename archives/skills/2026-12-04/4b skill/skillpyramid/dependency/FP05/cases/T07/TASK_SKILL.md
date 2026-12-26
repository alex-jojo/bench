# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut, ensuring the final output `walls_with_openings` is confirmed in the inventory.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids using existing wall network or footprints.
2. **Resolve Door Positions**: Locate openings in model coordinates using wall axes and network.
3. **Cut Openings**: Apply cuts to wall solids based on resolved door positions.
4. **Publish**: Finalize the deliverable once all required artifacts are confirmed.

## Retrieved Lessons
- **Sequence-based Floor-Plan Assembly**: Walls must be extruded, door positions resolved, and openings cut in sequence.
- **Dependency-fp05-r14**: Critical steps include `split_intersections`, `weld_endpoints`, and `resolve_door_positions` to ensure accurate openings.
- **Dependency-fp05-r09**: `extrude_walls` → `resolve_door_positions` → `cut_openings` is the validated workflow.

## Execution Checklist
1. **Check Wall Solids**:  
   - If `wall_solids` is not in `available_outputs`, execute `extrude_walls` (requires `wall_network` or `wall_footprints`).

2. **Resolve Door Positions**:  
   - If `door_positions` is missing, execute `resolve_door_positions` (requires `wall_axes` and `wall_network`).  
   - `wall_axes` may need to be extracted if not already available.

3. **Cut Openings**:  
   - If `walls_with_openings` is not confirmed, execute `cut_openings` (requires `wall_solids` and `door_positions`).

4. **Publish**:  
   - Only call `publish` when `walls_with_openings` is confirmed in `available_outputs` and all resources are sufficient.

## Cautions
- **Input Availability**: Ensure `wall_solids`, `door_positions`, and `walls_with_openings` are present before proceeding. Missing inputs void the candidate.
- **Single-Use Processing**: Repeating steps like `extrude_walls` or `resolve_door_positions` invalidates the order.
- **Resource Management**: Track work units (12 available) to avoid exceeding limits during multi-step operations.
- **Starting Stock**: `source_sheets` and `west_metric` are available, but `wall_axes` may need to be extracted if not already present.

Current observations and environment feedback always override this skill.