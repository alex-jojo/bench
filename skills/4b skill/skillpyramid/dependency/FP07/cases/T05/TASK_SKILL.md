# Walls with Openings Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with scheduled openings cut using existing wall axes, split axes, and starting stock outputs.

## Possible Strategies
1. **Confirm Wall Solids Availability**: Check if `wall_solids` is in the starting stock. If missing, extrude walls from `wall_axes` and `split_axes`.
2. **Resolve Door Positions**: Use `resolve_door_positions` to map scheduled openings to model coordinates.
3. **Cut Openings**: Apply `cut_openings` to `wall_solids` to produce `walls_with_openings`.
4. **Publish**: Use `publish` only when all required artifacts are confirmed in the inventory.

## Retrieved Lessons
- **Extrude Walls**: If `wall_solids` are missing, use `extrude_walls` with `wall_axes` and `split_axes` (from starting stock).
- **Resolve Door Positions**: This step is critical for precise opening placement and must precede `cut_openings`.
- **Cut Openings**: Directly produces `walls_with_openings` and is the final step in this workflow.

## Execution Checklist
1. **Inspect Inventory**: Verify `wall_solids` is available. If not:
   - Execute `extrude_walls` using `wall_axes` and `split_axes`.
2. **Resolve Door Positions**:
   - Ensure `wall_network` and `room_boundaries` are present (from prior steps).
   - Run `resolve_door_positions` to generate `door_positions`.
3. **Cut Openings**:
   - Use `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish**:
   - Confirm `walls_with_openings` is in `available_outputs`.
   - Execute `publish` to finalize the deliverable.

## Cautions
- **Work Unit Constraints**: Ensure sufficient work units for `extrude_walls` and `cut_openings`. Avoid redundant processing of already completed steps.
- **Dependency Chain**: `wall_axes` → `split_axes` → `extrude_walls` → `resolve_door_positions` → `cut_openings` must be followed sequentially.
- **Inventory Validation**: All required outputs (`walls_with_openings`, `door_positions`, `wall_solids`) must be confirmed in the inventory before publishing.
- **Starting Stock Utilization**: Reuse `split_axes`, `wall_axes`, and other pre-existing outputs to minimize redundant calibrations.

Current observations and environment feedback always override this skill.