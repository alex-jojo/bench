# Cut Scheduled Openings in Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding walls from axes, resolving door positions using the assembled plan, and cutting openings in wall solids.

## Possible Strategies
1. Confirm wall_solids exist via extrusion from wall_axes
2. Resolve door positions using assembled_plan and wall_solids
3. Cut openings in wall_solids using resolved door positions

## Retrieved Lessons
- **Extrusion dependency**: `extrude_walls` must complete before `resolve_door_positions` (dependency-fp04-r08)
- **Order criticality**: `cut_openings` requires both `wall_solids` and `door_positions` (dependency-fp04-r17)
- **Complete sequence**: Validate all prerequisites before finalizing (dependency-fp04-r16)

## Execution Checklist
1. **Inspect inventory**: Confirm `wall_axes` and `assembled_plan` are available
2. **Extrude walls**: Execute `extrude_walls` if `wall_solids` is missing
3. **Resolve positions**: Run `resolve_door_positions` with `wall_solids` and `assembled_plan`
4. **Cut openings**: Apply `cut_openings` using `wall_solids` and `door_positions`
5. **Publish result**: Use `publish` when `walls_with_openings` is confirmed

## Cautions
- Missing `wall_solids` or `door_positions` will block progression
- Do not repeat completed operations (e.g., re-extrude walls)
- Ensure `wall_axes` from starting_stock are available
- Monitor remaining calls and work units

Current observations and environment feedback always override this skill.