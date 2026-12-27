# Complete Floor-Wall Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete architectural model with room floors and walls, including all scheduled door openings, using sequential calibration, assembly, and spatial processing.

## Possible Strategies
1. **Calibrate Fragments**: Use `calibrate_west_sheet` to generate `west_metric` (since `east_metric` is already available).
2. **Assemble Plan**: Stitch east and west fragments into an assembled plan using `stitch_sheets`.
3. **Extract Axes**: Identify wall axes with `extract_wall_axes`.
4. **Split Intersections**: Process axes at crossings with `split_intersections`.
5. **Weld Endpoints**: Join wall endpoints into a coherent network with `weld_endpoints`.
6. **Resolve Openings**: Locate door positions with `resolve_door_positions`.
7. **Extrude Walls**: Generate full-height walls with `extrude_walls`.
8. **Cut Openings**: Create walls with door openings using `cut_openings`.
9. **Trace Rooms**: Identify room boundaries with `trace_rooms`.
10. **Build Floors**: Construct floor slabs using `build_floor_slabs`.
11. **Calibrate Mosaic**: Finalize the assembled drawing with `calibrate_mosaic`.
12. **Publish**: Confirm all required artifacts before final submission.

## Retrieved Lessons
- **model-construction-pipeline**: Requires sequential calibration, assembly, and spatial processing.
- **dependency-fp05-r03**: `calibrate_mosaic` is critical for final publication.
- **dependency-fp05-r19**: Scheduled door openings must be resolved with `resolve_door_positions`.

## Execution Checklist
1. **Calibrate West Sheet**: Run `calibrate_west_sheet` to generate `west_metric` (required for stitching).
2. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan`.
3. **Extract Wall Axes**: Execute `extract_wall_axes` to get `wall_axes`.
4. **Split Intersections**: Run `split_intersections` to produce `split_axes`.
5. **Weld Endpoints**: Use `weld_endpoints` to generate `wall_network`.
6. **Resolve Door Positions**: Run `resolve_door_positions` to map openings to model coordinates.
7. **Extrude Walls**: Execute `extrude_walls` to create `wall_solids`.
8. **Cut Openings**: Use `cut_openings` to produce `walls_with_openings`.
9. **Trace Rooms**: Run `trace_rooms` to identify `room_boundaries`.
10. **Build Floors**: Use `build_floor_slabs` with `room_boundaries` to generate `floor_slabs`.
11. **Calibrate Mosaic**: Run `calibrate_mosaic` to produce `metric_mosaic`.
12. **Publish**: Confirm `assembled_plan`, `wall_solids`, `floor_slabs`, and `door_positions` are confirmed before using `publish`.

## Cautions
- **Resource Management**: Track work units carefully (each processing step costs 1 unit).
- **Redundancy**: Avoid repeating completed operations (e.g., `calibrate_east_sheet` is already done).
- **Door Openings**: Ensure `resolve_door_positions` is completed before finalizing.
- **Calibration**: Always run `calibrate_mosaic` to meet publication requirements.
- **Order Dependency**: Steps must follow strict sequential order (calibrate → assemble → process → build → publish).