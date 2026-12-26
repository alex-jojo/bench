# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls, resolving door positions, and cutting openings using the assembled plan as starting material.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from footprints using `extrude_walls`.
2. **Resolve Door Positions**: Locate openings in model coordinates with `resolve_door_positions`.
3. **Cut Openings**: Apply scheduled openings to wall solids using `cut_openings`.
4. **Validate Output**: Confirm `walls_with_openings` is in inventory before publishing.

## Retrieved Lessons
- **Sequential Dependency**: `extrude_walls` → `resolve_door_positions` → `cut_openings` (from dependency-fp08-r19).
- **Starting Stock Utilization**: Use `assembled_plan` as foundation, avoiding redundant steps like `build_wall_footprints` if footprints are implicit (from dependency-fp08-r20).
- **Critical Prerequisites**: Ensure `wall_solids` and `door_positions` are present before `cut_openings` (from dependency-fp08-r05).

## Execution Checklist
- **Confirm Inputs**: 
  - `assembled_plan` must be in inventory (starting stock).
  - `wall_solids` must be generated via `extrude_walls` before `cut_openings`.
- **Execute Steps**:
  1. `extrude_walls` (requires `wall_footprints` from `assembled_plan`).
  2. `resolve_door_positions` (requires `door_positions` from scheduled openings).
  3. `cut_openings` (requires `wall_solids` and `door_positions`).
- **Final Validation**:
  - Check `walls_with_openings` is in inventory.
  - Use `inspect` to confirm all required outputs exist.
  - Call `publish` only when `walls_with_openings` is confirmed.

## Cautions
- **No Repeats**: Cannot re-execute completed operations like `extrude_walls` if `wall_solids` already exists.
- **Dependency Risks**: Missing `wall_solids` or `door_positions` will fail `cut_openings`.
- **Resource Limits**: Monitor work units (12 available) and remaining calls (14) to avoid exceeding limits.
- **Order Sensitivity**: `resolve_door_positions` must precede `cut_openings` to define opening locations.

Current observations and environment feedback always override this skill.