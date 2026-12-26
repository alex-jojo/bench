# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings cut by sequentially processing wall data, resolving door positions, and executing openings on wall solids.

## Possible Strategies
1. Extract wall axes from the assembled_plan to establish structural framework.
2. Split axes at intersections and weld endpoints to form a coherent wall network.
3. Build wall footprints and extrude them into full-height wall solids.
4. Resolve door positions from the schedule to determine opening locations.
5. Cut openings in wall solids using resolved door positions to produce walls_with_openings.
6. Publish the final output once all requirements are met.

## Retrieved Lessons
- **dependency-fp10-r18**: Requires `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` sequence with wall_solids and door_positions as prerequisites.
- **dependency-fp10-r05**: Confirms `resolve_door_positions` must precede `cut_openings` and validates the necessity of `wall_solids` for openings.
- **dependency-fp10-r19**: Emphasizes sequential construction of floor/wall components, ensuring intermediate outputs like `wall_solids` are available before openings are cut.

## Execution Checklist
- **Check**: Confirm `assembled_plan` and `source_sheets` are in starting_stock.  
- **Action**: `extract_wall_axes` → Verify `wall_axes` is available.  
- **Action**: `split_intersections` → Confirm `split_axes` produced.  
- **Action**: `weld_endpoints` → Ensure `wall_network` is generated.  
- **Action**: `build_wall_footprints` → Check `wall_footprints` output.  
- **Action**: `extrude_walls` → Validate `wall_solids` created.  
- **Action**: `resolve_door_positions` → Confirm `door_positions` available.  
- **Action**: `cut_openings` → Produce `walls_with_openings` as required output.  
- **Action**: `publish` → Execute only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Resource Limits**: Ensure remaining_calls ≥ 5 and work_units ≥ 8 to avoid premature termination.  
- **Order Sensitivity**: Skipping `extrude_walls` or `resolve_door_positions` will void the candidate.  
- **Inventory Checks**: Reuse `assembled_plan` and `source_sheets` without reprocessing.  
- **Failure Mode**: If `walls_with_openings` is missing, restart from `extract_wall_axes` with updated inputs.  

Current observations and environment feedback always override this skill.