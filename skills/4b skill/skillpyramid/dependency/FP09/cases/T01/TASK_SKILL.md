# Complete Floor Plan with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential floor-plan modeling with door integration to deliver a complete model with calibrated fragments, structured walls, and resolved door openings.

## Possible Strategies
1. **Calibrate Fragments**: Align east/west sheets using `calibrate_east_sheet`/`calibrate_west_sheet` (if not in starting stock).
2. **Assemble Plan**: Combine fragments into an assembled plan via `stitch_sheets`.
3. **Calibrate Mosaic**: Align the assembled plan with `calibrate_mosaic` (if not in starting stock).
4. **Extract Axes**: Identify wall axes with `extract_wall_axes`.
5. **Split Intersections**: Process axes at junctions with `split_intersections`.
6. **Weld Endpoints**: Unify wall endpoints into a network via `weld_endpoints`.
7. **Trace Rooms**: Define room boundaries with `trace_rooms`.
8. **Build Structures**: Generate floor slabs (`build_floor_slabs`) and wall footprints (`build_wall_footprints`).
9. **Extrude Walls**: Create full-height walls via `extrude_walls`.
10. **Resolve Doors**: Locate openings with `resolve_door_positions`.
11. **Cut Openings**: Modify walls with `cut_openings` to include door placements.
12. **Publish Model**: Finalize with `publish` after all artifacts are confirmed.

## Retrieved Lessons
- **floor-plan-modeling-sequence**: Calibration, stitching, and structural setup are critical for assembling a complete model.
- **sequential-floor-plan-modeling-workflow**: Door positioning depends on validated wall networks; publication requires all artifacts to be confirmed.
- **dependency-fp09-r12**: `resolve_door_positions` depends on prior wall-related operations to prepare the wall network for door placement.
- **dependency-fp09-r19**: Missing door resolution or wall integration steps can invalidate the final publication.

## Execution Checklist
1. **Inspect**: Confirm available outputs and remaining resources using `inspect`.
2. **Calibrate East Sheet**: Run `calibrate_east_sheet` if `east_metric` is not in starting stock.
3. **Calibrate West Sheet**: Run `calibrate_west_sheet` if `west_metric` is not in starting stock.
4. **Stitch Sheets**: Use `stitch_sheets` to combine fragments into an assembled plan.
5. **Calibrate Mosaic**: Run `calibrate_mosaic` if `metric_mosaic` is not in starting stock.
6. **Extract Wall Axes**: Use `extract_wall_axes` to define wall axes.
7. **Split Intersections**: Process axes at junctions with `split_intersections`.
8. **Weld Endpoints**: Unify wall endpoints via `weld_endpoints`.
9. **Trace Rooms**: Define room boundaries with `trace_rooms`.
10. **Build Floor Slabs**: Generate floor slabs using `build_floor_slabs`.
11. **Extrude Walls**: Create full-height walls via `extrude_walls`.
12. **Resolve Door Positions**: Locate openings with `resolve_door_positions`.
13. **Cut Openings**: Modify walls with `cut_openings` to include door placements.
14. **Publish**: Export the final model with `publish` after all artifacts are confirmed.

## Cautions
- Avoid repeating completed processing steps (e.g., re-calibrating already calibrated sheets).
- Ensure all required inputs (e.g., `wall_solids`, `door_positions`) are present before proceeding.
- Validate door positions with `resolve_door_positions` before cutting openings.
- If `assembled_plan` is in starting stock, confirm it aligns with the required `complete_model` before stitching.
- If `calibrate_mosaic` is skipped, verify that `assembled_plan` meets calibration requirements.
- Use `inspect` to check inventory status before each step to avoid voiding candidates.