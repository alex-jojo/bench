# Floor Plan Model Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural floor plan modeling requiring calibrated fragments, wall networks, room boundaries, and final model validation.

## Possible Strategies
1. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet` to align in a common frame.
2. Stitch fragments into an assembled plan via `stitch_sheets`.
3. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`) to define spatial relationships.
4. Weld endpoints (`weld_endpoints`) to connect wall segments, then trace rooms (`trace_rooms`) to identify boundaries.
5. Extrude walls (`extrude_walls`) and build footprints (`build_wall_footprints`) to create full-height wall solids.
6. Resolve door positions (`resolve_door_positions`) and cut openings (`cut_openings`) to finalize wall details.
7. Build floor slabs (`build_floor_slabs`) and validate all outputs before final submission via `publish`.

## Retrieved Lessons
- **floor-plan-model-construction**: Sequential workflow for calibration, spatial definition, and finalization.
- **dependency-fp10-r19**: Validated sequence of operations (build_floor_slabs → build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish) for complete_model delivery.
- **dependency-fp10-r10**: Dependency chain (resolve_door_positions → trace_rooms → build_floor_slabs → build_wall_footprints → extrude_walls → cut_openings → publish) ensures all artifacts are confirmed before publication.

## Execution Checklist
1. **Calibrate Fragments**: 
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch Fragments**: 
   - Use `stitch_sheets` to generate `assembled_plan`.
3. **Extract Axes**: 
   - Execute `extract_wall_axes` and `split_intersections` to create `wall_axes` and `split_axes`.
4. **Build Wall Network**: 
   - Run `weld_endpoints` to produce `wall_network`.
5. **Trace Rooms**: 
   - Use `trace_rooms` to generate `room_boundaries`.
6. **Construct Walls**: 
   - Execute `extrude_walls` (produces `wall_solids`) and `build_wall_footprints`.
7. **Resolve Door Positions**: 
   - Run `resolve_door_positions` to create `door_positions`.
8. **Cut Openings**: 
   - Use `cut_openings` on `wall_solids` to produce `walls_with_openings`.
9. **Build Floors**: 
   - Execute `build_floor_slabs` to generate `floor_slabs`.
10. **Finalize Model**: 
    - Confirm all outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`, `metric_mosaic`) are in `available_outputs`.
    - Call `publish` to export `complete_model`.

## Cautions
- Avoid repeating completed processing (e.g., reusing `calibrate_east_sheet` after it’s already run).
- Ensure all required inputs (e.g., `wall_solids`, `room_boundaries`, `door_positions`) are available before proceeding.
- Monitor work units and remaining calls to avoid exceeding resource limits.
- If `publish` fails, recheck inventory for missing outputs like `door_positions` or `complete_model`.
- Reordering independent operations (e.g., calibrating fragments before stitching) may void candidates.