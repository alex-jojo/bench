# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls, resolving door positions from split axes and wall axes, and cutting openings in sequence.

## Possible Strategies
1. Extrude wall footprints into full-height solids using `extrude_walls`
2. Resolve door positions using `resolve_door_positions` with wall_solids and assembled_plan
3. Cut openings in wall solids using `cut_openings` with resolved door positions

## Retrieved Lessons
- **resolve-door-positions-cut-openings-workflow**: Requires sequential execution of extrude_walls → resolve_door_positions → cut_openings
- **split_axes and wall_axes availability**: Must be present for door position resolution
- **wall_solids dependency**: Required as input for both door position resolution and opening cuts

## Execution Checklist
1. **Check wall_solids availability**:
   - If not present, execute `extrude_walls` (requires wall_footprints from starting_stock)
2. **Validate door positions**:
   - If door_positions missing, run `resolve_door_positions` with wall_solids and assembled_plan
3. **Execute cut_openings**:
   - Apply `cut_openings` to wall_solids using door_positions to produce walls_with_openings
4. **Confirm output**:
   - Verify walls_with_openings is in available_outputs
   - Ensure all intermediate outputs (wall_solids, door_positions) are present
5. **Finalize**:
   - Use `publish` to submit deliverable when all requirements are met

## Cautions
- Requires wall_footprints as prerequisite for extrude_walls (not listed in starting_stock)
- Split_axes and wall_axes must be available for door position resolution
- Cannot omit door position resolution between extrusion and opening cuts
- Failure to include wall_solids voids the candidate
- Ensure remaining work_units (12) and calls (14) are sufficient for all operations

Current observations and environment feedback always override this skill.