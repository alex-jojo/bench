# Cut Openings for Walls

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Cut scheduled openings in wall solids using resolved door positions, producing the required deliverable `walls_with_openings`.

## Possible Strategies
1. Verify wall_solids existence (extrude_walls if missing)
2. Resolve door positions using split_axes and wall_axes
3. Execute cut_openings with wall_solids and door_positions

## Retrieved Lessons
- **sequential-processing-complete-floor-plan**: Confirms sequential dependency of `extrude_walls` → `resolve_door_positions` → `cut_openings`
- **dependency-fp08-r19**: Validates that `extrude_walls` produces required `wall_solids` for openings
- **dependency-fp08-r05**: Demonstrates successful chain from `split_intersections` → `weld_endpoints` → `cut_openings` (adapted to current stock)

## Execution Checklist
- **Verify wall_solids**: 
  - If missing, execute `extrude_walls` using `wall_network` from starting_stock
- **Resolve door positions**: 
  - Execute `resolve_door_positions` with `split_axes` and `wall_axes` from starting_stock
- **Cut openings**: 
  - Execute `cut_openings` with `wall_solids` (from extrusion) and `door_positions` (from resolution)
- **Confirm completion**: 
  - Verify `walls_with_openings` appears in inventory
  - Ensure remaining_calls > 0 before final submission

## Cautions
- Requires `wall_solids` as input for `cut_openings`; if missing, extrusion is mandatory
- `split_axes` from starting_stock is critical for door position calculation
- Do not execute `cut_openings` without both `wall_solids` and `door_positions`
- Monitor work_units: extrusion and cutting consume resources

Current observations and environment feedback always override this skill.