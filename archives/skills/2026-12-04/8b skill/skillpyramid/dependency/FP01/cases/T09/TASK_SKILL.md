# Complete Floor-Wall Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with calibrated drawing fragments, extruded walls, and scheduled door openings, ensuring all required outputs are present before final submission.

## Possible Strategies
1. **Calibration First**: Calibrate the west fragment (`calibrate_west_sheet`) to obtain `west_metric`, then stitch with `source_sheets` to create `assembled_plan`.
2. **Wall Network Construction**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form `wall_network`.
3. **Extrusion and Openings**: Build wall footprints (`build_wall_footprints`), extrude walls (`extrude_walls`) to generate `wall_solids`, resolve door positions (`resolve_door_positions`), and cut openings (`cut_openings`) to produce `walls_with_openings`.
4. **Floor Slabs**: Construct floor slabs (`build_floor_slabs`) using room boundaries derived from wall networks.
5. **Final Validation**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before publishing.

## Retrieved Lessons
- **Floor Slabs as Precondition** (`dependency-fp01-r03`): `build_floor_slabs` must execute before `publish` to validate model completeness.
- **Extrusion Dependency** (`dependency-fp01-r08`): `extrude_walls` is mandatory to generate `wall_solids`, which are prerequisites for `cut_openings`.
- **Sequential Calibration** (`modularized-floor-plan-assembly-schema`): Calibrate fragments (`calibrate_west_sheet`) before assembling the plan (`stitch_sheets`).
- **Door Positioning** (`dependency-fp01-r04`): `resolve_door_positions` requires `wall_solids` to map openings accurately.

## Execution Checklist
- **Step 1**: `calibrate_west_sheet` (missing `west_metric` in starting_stock) → produce `west_metric`.
- **Step 2**: `stitch_sheets` (use `source_sheets` and `west_metric`) → produce `assembled_plan`.
- **Step 3**: `extract_wall_axes` → produce `wall_axes`.
- **Step 4**: `split_intersections` → produce `split_axes`.
- **Step 5**: `weld_endpoints` → produce `wall_network`.
- **Step 6**: `build_wall_footprints` → produce `wall_footprints`.
- **Step 7**: `extrude_walls` → produce `wall_solids`.
- **Step 8**: `resolve_door_positions` → produce `door_positions`.
- **Step 9**: `cut_openings` → produce `walls_with_openings`.
- **Step 10**: `build_floor_slabs` → produce `floor_slabs`.
- **Step 11**: `inspect` (verify `floor_slabs`, `walls_with_openings`, `assembled_plan` are present) → proceed to `publish`.

## Cautions
- **Missing West Metric**: Starting_stock lacks `west_metric`; calibrate it first to avoid dependency failures.
- **Work Unit Limit**: 12 work units allocated—optimize sequence to avoid exceeding limits (e.g., prioritize critical steps like extrusion).
- **Dependency Order**: Repeating steps (e.g., `extrude_walls` after `wall_solids` exists) voids the candidate; strict sequence is required.
- **Final Validation**: Only use `publish` when all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in inventory.

Current observations and environment feedback always override this skill.