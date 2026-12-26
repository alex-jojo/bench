# Cut Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by validating prerequisites, resolving door positions, and cutting openings in walls.

## Possible Strategies
1. Validate `wall_solids` and `assembled_plan` are present
2. Resolve door positions using `assembled_plan` and `wall_network`
3. Cut openings in `wall_solids` with resolved door positions

## Retrieved Lessons
- **Validate dependencies**: `wall_solids` and `assembled_plan` must exist before cutting (from `dependency-fp06-r04`)
- **Door position resolution**: Requires `assembled_plan` and `wall_network` (from `dependency-fp06-r01`)
- **Sequence dependency**: `resolve_door_positions` must precede `cut_openings` (from `dependency-fp06-r16`)

## Execution Checklist
- **Confirm `wall_solids` exists**: 
  - If missing, execute `extrude_walls` to generate from `wall_footprints` (implicit in starting_stock)
- **Verify `assembled_plan` is present**: 
  - Confirmed from starting_stock
- **Check `wall_network` availability**: 
  - If missing, execute `weld_endpoints` to join `wall_axes` (from `extract_wall_axes`)
- **Resolve door positions**: 
  - Execute `resolve_door_positions` using `assembled_plan` and `wall_network`
- **Cut openings**: 
  - Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`

## Cautions
- Fails if `wall_solids` or `assembled_plan` is missing
- Requires `wall_network` for door position resolution
- Cannot proceed without prerequisite tools like `extrude_walls` or `weld_endpoints`
- Missing inputs will void the candidate and end the order

Current observations and environment feedback always override this skill.