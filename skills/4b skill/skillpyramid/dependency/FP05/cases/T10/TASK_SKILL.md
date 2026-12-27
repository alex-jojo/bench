# Resolve Door Positions Pipeline

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates by leveraging calibrated fragments, assembled plans, and wall data processing.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to establish metric standards for the drawing fragments.
2. **Assemble Plan**: Stitch fragments into an `assembled_plan` using `stitch_sheets`.
3. **Extract Axes**: Identify wall axes with `extract_wall_axes`.
4. **Split Intersections**: Process axes at crossings with `split_intersections`.
5. **Weld Endpoints**: Join wall endpoints into a coherent network with `weld_endpoints`.
6. **Extrude Walls**: Generate full-height wall solids with `extrude_walls`.
7. **Cut Openings**: Locate and cut scheduled openings in walls using `cut_openings`.
8. **Resolve Positions**: Use `resolve_door_positions` to map openings to model coordinates.
9. **Publish**: Confirm all artifacts are confirmed before final submission.

## Retrieved Lessons
- **model-construction-pipeline**: Sequential calibration/assembly workflow is critical for accurate door positioning.
- **dependency-fp05-r19**: Door positions require calibrated fragments, split axes, and welded endpoints for accurate model coordinates.
- **dependency-fp05-r14**: Walls_with_openings depend on split_intersections, weld_endpoints, and cut_openings for structural integrity.

## Execution Checklist
1. **Calibrate East/West Sheets**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch Fragments**: Use `stitch_sheets` to create `assembled_plan` from source_sheets.
3. **Extract Wall Axes**: Execute `extract_wall_axes` to generate `wall_axes`.
4. **Split Intersections**: Run `split_intersections` to produce `split_axes`.
5. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.
6. **Extrude Walls**: Generate `wall_solids` with `extrude_walls`.
7. **Cut Openings**: Apply `cut_openings` to produce `walls_with_openings`.
8. **Resolve Door Positions**: Run `resolve_door_positions` to generate `door_positions`.
9. **Publish**: Use `publish` only when `door_positions` and all required artifacts are confirmed in `available_outputs`.

## Cautions
- Ensure all prerequisite processing (calibration, wall extrusion) is complete before resolving door positions.
- Avoid repeating single-use operations (e.g., `calibrate_east_sheet` already run).
- If `door_positions` is missing, verify that `split_axes`, `wall_network`, and `wall_solids` are confirmed.
- Use `inspect` to verify inventory before proceeding to avoid invalid actions.
- Final `publish` is only valid when all required outputs (`door_positions`, `metric_mosaic`, etc.) are confirmed.