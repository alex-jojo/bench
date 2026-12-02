# Floor-Plan Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a floor-plan model by sequentially applying wall preparation, door positioning, and structural completion operations to ensure spatial coherence and meet the required deliverable.

## Possible Strategies
1. **Wall Preparation**: Extract wall axes, split intersections, weld endpoints, and build wall footprints to establish the wall network.
2. **Door Processing**: Resolve door positions using wall axes and network, then cut scheduled openings in wall solids.
3. **Structural Completion**: Extrude walls to full height, trace room boundaries, build floor slabs, and stitch fragments into a unified model.
4. **Publication**: Confirm all required artifacts before finalizing the model.

## Retrieved Lessons
- **Sequential Assembly**: Follow the order: `extract_wall_axes` → `split_intersections` → `weld_endpoints` → `build_wall_footprints` → `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` → `stitch_sheets`.
- **Calibration**: If `assembled_plan` is not in starting stock, calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`.
- **Publication**: Only call `publish` when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are confirmed in `available_outputs`.

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` to get `wall_axes` (required for wall network alignment).
2. **Split Intersections**: Apply `split_intersections` to generate `split_axes` (necessary for axis splitting).
3. **Weld Endpoints**: Execute `weld_endpoints` to create `wall_network` (unifies wall endpoints).
4. **Build Wall Footprints**: Run `build_wall_footprints` to produce `wall_footprints` (foundation for wall structures).
5. **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` (full-height walls).
6. **Resolve Door Positions**: Apply `resolve_door_positions` to get `door_positions` (locates openings in model coordinates).
7. **Cut Openings**: Execute `cut_openings` to create `walls_with_openings` (finalizes door openings).
8. **Trace Rooms**: Run `trace_rooms` to get `room_boundaries` (identifies enclosed rooms).
9. **Calibrate Fragments**: If `assembled_plan` is not in starting stock, calibrate east and west sheets using `calibrate_east_sheet` and `calibrate_west_sheet`.
10. **Stitch Sheets**: Use `stitch_sheets` to generate `assembled_plan` (unifies fragments into a single model).
11. **Build Floor Slabs**: Apply `build_floor_slabs` to produce `floor_slabs` (completes floor structure).
12. **Publish**: Call `publish` only when all required artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are confirmed in `available_outputs`.

## Cautions
- **Single-Use Processing**: Do not repeat completed operations (e.g., `extrude_walls` after `wall_solids` is already present).
- **Resource Management**: Track work units and ensure sufficient resources for all steps.
- **Dependency Checks**: Verify that all required outputs (e.g., `wall_axes`, `split_axes`, `door_positions`) are present before proceeding.
- **Calibration**: If `assembled_plan` is already in starting stock, skip calibration steps to avoid unnecessary processing.
- **Publication**: Only publish when all artifacts are confirmed; incomplete processing voids the candidate.

Current observations and environment feedback always override this skill.