# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using available plan fragments and network data.

## Possible Strategies
1. Resolve door positions using `assembled_plan` and `wall_network`
2. Extrude wall network into solid walls
3. Cut openings using resolved door positions and wall solids
4. Verify all required outputs are available before submission

## Retrieved Lessons
- **dependency-fp03-r16**: Requires `resolve_door_positions → extrude_walls → cut_openings` sequence
- **dependency-fp03-r11**: Needs `assembled_plan` and `wall_network` for door position resolution
- **dependency-fp03-r09**: Emphasizes sequential processing for model assembly

## Execution Checklist
- **Check inputs**: Confirm `assembled_plan` and `wall_network` are available (present in starting stock)
- **Resolve door positions**: Use `resolve_door_positions` to determine opening locations
- **Extrude walls**: Apply `extrude_walls` to create `wall_solids` from `wall_network`
- **Cut openings**: Execute `cut_openings` with `door_positions` and `wall_solids` to produce `walls_with_openings`
- **Verify completion**: Confirm `walls_with_openings` is in inventory
- **Submit deliverable**: Use `publish` when all required outputs are available

## Cautions
- Missing `wall_solids` will block `cut_openings`
- Repeating `resolve_door_positions` after `door_positions` is created voids the candidate
- Ensure 1 work unit remains for submission
- Do not omit `extrude_walls` even if `wall_network` appears sufficient

Current observations and environment feedback always override this skill.