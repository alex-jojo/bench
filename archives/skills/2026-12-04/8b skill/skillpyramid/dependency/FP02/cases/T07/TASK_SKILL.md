# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially extruding walls from footprints, resolving door positions, and cutting openings using calibrated assemblies

## Possible Strategies
1. Verify assembled_plan availability
2. Extrude walls to create wall_solids (if not already present)
3. Resolve door positions for openings
4. Cut openings in wall solids
5. Confirm walls_with_openings completion

## Retrieved Lessons
- **Mandatory Step**: `cut_openings` must execute after `resolve_door_positions` and before `publish` (dependency-fp02-r03)
- **Dependency Chain**: `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp02-r06)
- **Sequential Processing**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (dependency-fp02-r12)

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm available_outputs includes `assembled_plan` and check for existing `wall_solids`  
2. **Extrude Walls**: If `wall_solids` missing, execute `extrude_walls` (requires `wall_footprints` from `assembled_plan`)  
3. **Resolve Door Positions**: Execute `resolve_door_positions` (requires `wall_network` from `split_intersections` and `weld_endpoints`)  
4. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions`  
5. **Verify Completion**: Confirm `walls_with_openings` is in inventory  
6. **Publish**: Use `publish` when all required outputs are present  

## Cautions
- Requires `assembled_plan` as input
- Must maintain work unit budget (12 units available)
- Avoid redundant processing of completed steps
- Ensure `wall_network` is formed before resolving door positions
- Do not skip `extrude_walls` if `wall_solids` are missing
- Publication fails without `walls_with_openings`

Current observations and environment feedback always override this skill.