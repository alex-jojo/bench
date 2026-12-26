# Complete Floor Plan with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor plan model with all scheduled door openings by sequentially calibrating fragments, constructing walls and floors, and resolving door positions.

## Possible Strategies
1. Calibrate east and west fragments to align with the supplied source sheets.
2. Stitch fragments into a unified plan to create an assembled drawing.
3. Extract wall axes and split intersections to define wall networks.
4. Trace rooms and resolve door positions in model coordinates.
5. Construct full-height walls and floors with scheduled openings.

## Retrieved Lessons
- **Sequential-floor-plan-workflow**: Ensures step-ordering for calibration, stitching, and structural creation.
- **dependency-fp03-r11**: Emphasizes that door positioning requires prior wall axis extraction, intersection splitting, and room tracing.
- **dependency-fp03-r18**: Validates resource management patterns, ensuring single-use processing and correct output dependencies.

## Execution Checklist
1. **Calibrate Fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch Fragments**: Use `stitch_sheets` to create `assembled_plan` from calibrated fragments.
3. **Extract Wall Axes**: Execute `extract_wall_axes` to generate `wall_axes`.
4. **Split Intersections**: Run `split_intersections` to produce `split_axes`.
5. **Weld Endpoints**: Use `weld_endpoints` to form `wall_network`.
6. **Trace Rooms**: Run `trace_rooms` to generate `room_boundaries`.
7. **Resolve Door Positions**: Execute `resolve_door_positions` to produce `door_positions`.
8. **Cut Openings**: Use `cut_openings` to modify `wall_solids` into `walls_with_openings`.
9. **Build Floor Slabs**: Run `build_floor_slabs` to generate `floor_slabs`.
10. **Publish**: Confirm all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are in the inventory before using `publish`.

## Cautions
- Ensure `assembled_plan` and `wall_network` are confirmed before resolving door positions.
- Avoid repeating completed steps (e.g., `extrude_walls` after `wall_solids` is already in inventory).
- Validate that `door_positions` and `walls_with_openings` are explicitly generated, not inferred.
- If `calibrate_mosaic` or `stitch_sheets` are unnecessary (e.g., `assembled_plan` is already in starting stock), skip them to save work units.
- Always check that `work_units` and `remaining_calls` are sufficient for all steps.