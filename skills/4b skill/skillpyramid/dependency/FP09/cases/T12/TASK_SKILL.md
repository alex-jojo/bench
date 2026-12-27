# Floor-Plan Modeling Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential floor-plan modeling with pre-existing components, focusing on calibration, structural setup, and final publication to deliver a complete model with door openings.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_mosaic` to combine east/west metrics into a unified metric mosaic (required for final publication).
2. **Build Structures**: Generate floor slabs (`build_floor_slabs`) and wall solids (`extrude_walls`) using available wall network and room boundaries.
3. **Resolve Doors**: Leverage existing `door_positions` to cut openings in walls via `cut_openings`.
4. **Publish Model**: Finalize with `publish` after confirming all required artifacts.

## Retrieved Lessons
- **Calibration-Assembly Workflow**: Ensure `calibrate_mosaic` is used to align fragments before final publication.
- **Structural Setup**: Use `build_floor_slabs` and `extrude_walls` to generate foundational elements.
- **Door Integration**: `cut_openings` requires wall_solids, which are derived from `extrude_walls`.

## Execution Checklist
1. **Calibrate Mosaic**: Run `calibrate_mosaic` to produce `metric_mosaic` (required for final acceptance).
2. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs` (not in starting stock).
3. **Extrude Walls**: Run `extrude_walls` to create `wall_solids` (not in starting stock).
4. **Cut Openings**: Use `cut_openings` with `wall_solids` to produce `walls_with_openings`.
5. **Publish Model**: Call `publish` only when `floor_slabs`, `wall_solids`, `walls_with_openings`, and `door_positions` are confirmed in `available_outputs`.

## Cautions
- **Avoid Repeats**: Do not rerun `calibrate_east_sheet`, `calibrate_west_sheet`, or `stitch_sheets` as their outputs are already in starting stock.
- **Metric Mosaic**: `calibrate_mosaic` is mandatory for final publication, even if `assembled_plan` is present.
- **Door Positions**: `door_positions` from starting stock are pre-validated, so `resolve_door_positions` is skipped.
- **Resource Limits**: Monitor `work_units` and `remaining_calls` to avoid exceeding constraints.

Current observations and environment feedback always override this skill.