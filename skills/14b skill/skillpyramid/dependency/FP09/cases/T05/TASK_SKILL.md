# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver structural wall models with all scheduled openings cut (`walls_with_openings`) from calibrated plan data.

## Possible Strategies
Follow a dependency chain to ensure wall geometry is defined, openings are positioned, and then cut into the solids. Key steps include building wall footprints, extruding walls, resolving door positions, and cutting openings.

## Retrieved Lessons
- **model-assembly-structural-workflow**: Confirms the need to calibrate fragments, extract axes, weld endpoints, and resolve door positions before cutting openings.
- **dependency-fp09-r05**: Validates the sequence `build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings` as required for `walls_with_openings`.
- **dependency-fp09-r14**: Highlights that `resolve_door_positions` must precede `cut_openings` and that `split_intersections` must precede `weld_endpoints`.

## Execution Checklist
1. **Verify prerequisites**: Use `inspect` to confirm `assembled_plan`, `split_axes`, and `wall_axes` are in inventory (already present in starting_stock).
2. **Build wall footprints**: Execute `build_wall_footprints` to generate `wall_footprints` (required input for `extrude_walls`).
3. **Generate wall solids**: Run `extrude_walls` to create `wall_solids` (required input for `cut_openings`).
4. **Resolve door positions**: Execute `resolve_door_positions` to generate `door_positions` (required input for `cut_openings`).
5. **Cut openings**: Run `cut_openings` to produce `walls_with_openings` (the required deliverable).
6. **Final verification**: Confirm `walls_with_openings` is in inventory and all steps completed without error.
7. **Publish deliverable**: Use `publish` only when `walls_with_openings` is confirmed.

## Cautions
- Repeating completed operations (e.g., `extrude_walls` if `wall_solids` already exists) voids the workflow.
- `resolve_door_positions` must precede `cut_openings`; reversing this order will fail.
- Work unit limits (12 available) must be respected across all operations.
- `publish` is invalid unless `walls_with_openings` is explicitly in inventory.

Current observations and environment feedback always override this skill.