# Create Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by resolving door positions from split axes and cutting openings into wall solids.

## Possible Strategies
1. **Build wall footprints** using `wall_axes` to create `wall_footprints`.
2. **Extrude walls** to produce `wall_solids` from `wall_footprints`.
3. **Resolve door positions** using `split_axes` to determine `door_positions`.
4. **Cut openings** into `wall_solids` with `door_positions` to produce `walls_with_openings`.

## Retrieved Lessons
- **Standardized sequence**: `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` (from `create-walls-with-openings`).
- **Axis splitting prerequisite**: `split_axes` is required for `resolve_door_positions` (from `dependency-fp02-r10`).
- **Wall solids dependency**: `wall_solids` must exist before `cut_openings` (from `dependency-fp02-r03`).

## Execution Checklist
- **Check for `wall_axes`**: Confirm `wall_axes` is available from starting stock.
- **Build wall footprints**: Use `build_wall_footprints` to generate `wall_footprints` (if missing).
- **Extrude walls**: Apply `extrude_walls` to create `wall_solids` from `wall_footprints`.
- **Resolve door positions**: Use `resolve_door_positions` with `split_axes` (from starting stock) to produce `door_positions`.
- **Cut openings**: Execute `cut_openings` using `wall_solids` and `door_positions` to generate `walls_with_openings`.
- **Verify output**: Confirm `walls_with_openings` is in inventory before proceeding.

## Cautions
- **Avoid redundant steps**: Do not repeat `build_wall_footprints` or `extrude_walls` if their outputs are already present.
- **Dependency order**: `split_axes` must be available before `resolve_door_positions`; `wall_solids` must exist before `cut_openings`.
- **Inventory validation**: Ensure all intermediate outputs (`wall_footprints`, `wall_solids`, `door_positions`) are present before executing `cut_openings`.

Current observations and environment feedback always override this skill.