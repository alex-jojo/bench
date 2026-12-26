# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by sequentially extruding walls, resolving door positions, and cutting openings.

## Possible Strategies
1. **Extrude Walls**: Generate full-height wall solids from wall footprints.
2. **Resolve Door Positions**: Locate openings using the assembled plan.
3. **Cut Openings**: Integrate door positions into wall solids to produce `walls_with_openings`.
4. **Publish**: Export the final deliverable once all prerequisites are met.

## Retrieved Lessons
- **Dependency Chain**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (validated in dependency-fp04-r19).
- **Critical Prerequisites**: `assembled_plan` (from starting_stock) is required for `resolve_door_positions`; `wall_solids` (from `extrude_walls`) is required for `cut_openings`.
- **Failure Mode**: Missing `wall_solids` or `door_positions` prevents successful `cut_openings` (dependency-fp04-r08).

## Execution Checklist
- **Check Inventory**: Confirm `wall_axes` (from starting_stock) and `assembled_plan` (from starting_stock) are available.
- **Build Wall Footprints**: Execute `build_wall_footprints` to produce `wall_footprints` (required for `extrude_walls`).
- **Extrude Walls**: Use `extrude_walls` with `wall_footprints` to generate `wall_solids` (required for `cut_openings`).
- **Resolve Door Positions**: Run `resolve_door_positions` with `assembled_plan` to obtain `door_positions` (required for `cut_openings`).
- **Cut Openings**: Perform `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
- **Publish**: Use `publish` only if `walls_with_openings` is confirmed in inventory and work units/calls remain sufficient.

## Cautions
- **Missing Inputs**: If `wall_solids` or `door_positions` are absent, `cut_openings` will fail. Verify all prerequisites before proceeding.
- **Work Units**: Monitor remaining work units (initially 12). Each tool call consumes 1 work unit; ensure sufficient units for all steps.
- **Call Limits**: 14 calls are available. Avoid redundant steps (e.g., reusing completed tools) to preserve call limits.
- **Inventory Checks**: Always inspect (`inspect`) to confirm outputs are present before dependent steps.

Current observations and environment feedback always override this skill.