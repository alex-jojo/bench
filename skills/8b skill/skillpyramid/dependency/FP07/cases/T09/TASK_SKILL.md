# Complete Model Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural model with calibrated walls, floors, and door openings by following sequential processing steps and optimizing resource usage.

## Possible Strategies
1. **Assemble Plan Fragments**: Combine east and west fragments into a unified plan using `stitch_sheets`.
2. **Calibrate Metrics**: Ensure metric alignment across fragments using `calibrate_west_sheet` and `calibrate_mosaic`.
3. **Extrude Walls**: Convert 2D wall footprints into 3D solids with `extrude_walls`.
4. **Cut Openings**: Create scheduled door openings using `cut_openings` after resolving door positions.
5. **Resolve Door Positions**: Determine opening locations using `resolve_door_positions` with wall network and room boundaries.
6. **Build Floors**: Construct room floor slabs with `build_floor_slabs`.
7. **Publish**: Finalize the model using `publish` once all required outputs are available.

## Retrieved Lessons
- **Wall Extrusion and Openings**: `extrude_walls` must precede `cut_openings` (dependency-fp07-r09).
- **Sequential Processing**: Follow `extrude_walls → trace_rooms → resolve_door_positions → build_floor_slabs` (dependency-fp07-r10).
- **Floor Slabs as Precondition**: `build_floor_slabs` is required before `publish` (dependency-fp07-r02).
- **Door Position Dependencies**: `resolve_door_positions` requires `wall_network` and `room_boundaries` (dependency-fp07-r12).

## Execution Checklist
1. **Assemble Plan**:
   - Use `stitch_sheets` on `source_sheets` to produce `assembled_plan`.
2. **Calibrate Metrics**:
   - Apply `calibrate_west_sheet` to `source_sheets` to generate `west_metric`.
   - Use `calibrate_mosaic` with `assembled_plan`, `east_metric`, and `west_metric` to create `metric_mosaic`.
3. **Extrude Walls**:
   - Execute `extrude_walls` on `wall_footprints` to produce `wall_solids`.
4. **Resolve Door Positions**:
   - Run `extract_wall_axes` on `assembled_plan` to get `wall_axes`.
   - Apply `split_intersections` to `wall_axes` for `split_axes`.
   - Use `weld_endpoints` on `split_axes` to create `wall_network`.
   - Trace rooms with `trace_rooms` to produce `room_boundaries`.
   - Resolve door positions using `resolve_door_positions` with `wall_network` and `room_boundaries` to get `door_positions`.
5. **Cut Openings**:
   - Cut openings with `cut_openings` on `wall_solids` and `door_positions` to generate `walls_with_openings`.
6. **Build Floors**:
   - Construct floors using `build_floor_slabs` on `room_boundaries` to produce `floor_slabs`.
7. **Publish**:
   - Use `publish` only when `assembled_plan`, `metric_mosaic`, `wall_solids`, `walls_with_openings`, `door_positions`, and `floor_slabs` are available.

## Cautions
- **Work Unit Limits**: Use 12 work units efficiently; avoid redundant steps.
- **Missing Inputs**: Ensure all prerequisites (e.g., `wall_network`, `room_boundaries`) are available before executing dependent steps.
- **Calibration**: `calibrate_mosaic` requires both `east_metric` and `west_metric`; calibrate the west fragment if missing.
- **Order Sensitivity**: `extrude_walls` must precede `cut_openings`, and `resolve_door_positions` depends on wall network/room boundaries.

Current observations and environment feedback always override this skill.