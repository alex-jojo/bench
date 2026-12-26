# Walls with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by extruding wall footprints, resolving door positions from the assembled plan, and cutting openings using calibrated metrics.

## Possible Strategies
1. Build wall footprints from source sheets to create foundational wall outlines.
2. Extrude walls to generate full-height wall solids (`wall_solids`).
3. Resolve door positions using the assembled plan and existing wall network.
4. Cut openings in wall solids using resolved door positions.

## Retrieved Lessons
- **wall-network-calibration-and-construction**: Wall network (`wall_network`) is prerequisite for door positioning and must be validated before proceeding.
- **dependency-fp09-r04**: Requires `build_wall_footprints` → `extrude_walls` → `cut_openings` sequence for valid openings.
- **dependency-fp09-r18**: Confirms `resolve_door_positions` must precede `cut_openings` to ensure accurate opening placement.

## Execution Checklist
- **Confirm Inputs**: Ensure `source_sheets` (for `build_wall_footprints`), `assembled_plan` (for `resolve_door_positions`), and `wall_network` (from starting stock) are available.
- **Build Wall Footprints**: Execute `build_wall_footprints` to create `wall_footprints` from `source_sheets`.
- **Extrude Walls**: Run `extrude_walls` with `wall_footprints` to produce `wall_solids`.
- **Resolve Door Positions**: Call `resolve_door_positions` using `assembled_plan` and `wall_network` to determine opening locations.
- **Cut Openings**: Apply `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.
- **Finalize**: Use `publish` only when `walls_with_openings` is confirmed in inventory.

## Cautions
- **Prerequisite Validation**: Skip steps if `wall_network` or `source_sheets` are missing; these are critical for accurate openings.
- **Work Unit Limits**: `extrude_walls` (1 unit) and `cut_openings` (1 unit) consume resources; ensure remaining work units (≥2) before execution.
- **Order Sensitivity**: Do not reorder `resolve_door_positions` before `extrude_walls`; door positions depend on wall solids.
- **Inventory Checks**: Verify `wall_solids` and `door_positions` exist before `cut_openings` to avoid invalid actions.

Current observations and environment feedback always override this skill.