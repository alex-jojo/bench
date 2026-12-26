# Cut Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Process scheduled openings in walls by first generating full-height wall solids, locating door positions, and then cutting the openings to produce `walls_with_openings`.

## Possible Strategies
1. **Confirm Wall Solids**: Check if `wall_solids` is available. If not, run `extrude_walls` to generate them.
2. **Resolve Door Positions**: Ensure `door_positions` are available by running `resolve_door_positions` if missing.
3. **Cut Openings**: Apply `cut_openings` to modify wall_solids into walls_with_openings.
4. **Publish**: Export the final deliverable only when all required artifacts are confirmed.

## Retrieved Lessons
- **sequential-architectural-model-construction**: Emphasizes sequential tool application, ensuring dependencies (e.g., wall_solids before cut_openings) are met.
- **dependency-fp04-r19**: Validates that `resolve_door_positions` must precede `cut_openings` to provide spatial context for openings.
- **dependency-fp04-r14**: Confirms the critical sequence `extrude_walls → trace_rooms → resolve_door_positions → cut_openings` for reliable output.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_solids` is in `available_outputs`. If missing:
   - Run `extrude_walls` (costs 1 work unit).
2. **Resolve Door Positions**: Check `door_positions` is available. If missing:
   - Run `resolve_door_positions` (requires `wall_axes` and `wall_solids`).
3. **Cut Openings**: Execute `cut_openings` (requires `wall_solids` and `door_positions`).
4. **Publish**: Use `publish` only when `walls_with_openings` is confirmed in `available_outputs`.

## Cautions
- **Resource Constraints**: `extrude_walls` and `resolve_door_positions` consume work units; avoid redundant steps.
- **Order Dependency**: `cut_openings` cannot proceed without `wall_solids` and `door_positions`.
- **Single-Use Processing**: Repeating completed steps (e.g., `extrude_walls`) voids the candidate.
- **Starting Stock**: `assembled_plan` and `source_sheets` are available but not directly used in this task.

Current observations and environment feedback always override this skill.