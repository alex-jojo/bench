# Complete Floor and Wall Model with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete architectural model with floor slabs, walls, and scheduled door openings by sequentially processing drawing fragments, calibrating components, extracting wall axes, resolving openings, and assembling outputs.

## Possible Strategies
1. **Fragment Calibration**: Calibrate east and west fragments to align coordinate systems.
2. **Axis Processing**: Extract and split wall axes to define wall networks and intersections.
3. **Wall Modeling**: Weld endpoints into coherent wall networks, trace room boundaries, and extrude walls to generate solids.
4. **Opening Resolution**: Resolve door positions and cut openings in walls using calibrated metrics.
5. **Structure Generation**: Build floor slabs and wall footprints based on room boundaries and wall networks.
6. **Final Validation**: Stitch fragments, validate all outputs, and publish the complete model.

## Retrieved Lessons
- **Fragment-to-Model Decomposition**: Use `stitch_sheets` to combine east/west fragments after calibration (architectural-model-construction-pattern-workflow).
- **Wall Model Preparation**: Follow `weld_endpoints → resolve_door_positions → trace_rooms → extrude_walls → cut_openings` for wall openings (dependency-fp09-r14).
- **Metric Calibration**: Use `calibrate_mosaic` to align assembled fragments (dependency-fp09-r16).

## Execution Checklist
1. **Calibrate West Sheet**: Use `calibrate_west_sheet` to generate `west_metric` (required if not in starting stock).
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan` from `east_metric` and `west_metric`.
3. **Calibrate Mosaic**: Use `calibrate_mosaic` to generate `metric_mosaic` for unified alignment.
4. **Extract Wall Axes**: Use `extract_wall_axes` to get `wall_axes`.
5. **Split Intersections**: Use `split_intersections` to create `split_axes`.
6. **Weld Endpoints**: Use `weld_endpoints` to generate `wall_network`.
7. **Trace Rooms**: Use `trace_rooms` to get `room_boundaries`.
8. **Extrude Walls**: Use `extrude_walls` to create `wall_solids`.
9. **Resolve Door Positions**: Use `resolve_door_positions` to get `door_positions`.
10. **Cut Openings**: Use `cut_openings` to generate `walls_with_openings`.
11. **Build Floor Slabs**: Use `build_floor_slabs` to get `floor_slabs`.
12. **Build Wall Footprints**: Use `build_wall_footprints` to get `wall_footprints`.
13. **Publish**: Use `publish` only when all artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in `available_outputs`.

## Cautions
- Ensure `west_metric` is calibrated if not in starting stock.
- Avoid redundant calibrations of already completed outputs (e.g., `east_metric`).
- Verify all required outputs (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are present before publishing.
- If `assembled_plan` is already in starting stock, skip `stitch_sheets` and `calibrate_mosaic` unless alignment is critical.
- Missing intermediate outputs (e.g., `wall_network`, `room_boundaries`) invalidate deliverables.