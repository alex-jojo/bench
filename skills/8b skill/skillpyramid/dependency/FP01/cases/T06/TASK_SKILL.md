# Resolve Door Positions from Fragments

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Derive door positions in model coordinates from calibrated drawing fragments without full model assembly.

## Possible Strategies
1. Calibrate east and west fragments to establish a unified metric system
2. Stitch fragments into an assembled plan
3. Extract and process wall axes to form a coordinate network
4. Resolve door positions using the calibrated coordinate system

## Retrieved Lessons
- **Calibration First**: Door position resolution requires calibrated fragments (`calibrate_east_sheet`, `calibrate_west_sheet`) to establish a common metric framework (from `dependency-fp01-r01`).
- **Assembled Plan Dependency**: Door positions must be resolved after stitching fragments into an assembled plan (`stitch_sheets`) to align coordinate systems (from `dependency-fp01-r01`).
- **Wall Network Requirement**: Door position resolution depends on a wall network created through axis extraction, splitting, and endpoint welding (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) (from `dependency-fp01-r04`).
- **Explicit Resolution Step**: `resolve_door_positions` must be explicitly called after preparing the coordinate network (from `dependency-fp01-r04`).

## Execution Checklist
1. **Verify Calibration**: Confirm `east_metric` and `west_metric` are available from starting stock
2. **Stitch Fragments**: Use `stitch_sheets` with `source_sheets` to create `assembled_plan`
3. **Extract Axes**: Run `extract_wall_axes` to generate `wall_axes`
4. **Split Intersections**: Use `split_intersections` on `wall_axes` to produce `split_axes`
5. **Weld Endpoints**: Execute `weld_endpoints` to form `wall_network`
6. **Resolve Positions**: Call `resolve_door_positions` using `wall_network` to generate `door_positions`
7. **Validate Output**: Confirm `door_positions` is in inventory before finalizing
8. **Publish Result**: Use `publish` tool when all required outputs are available

## Cautions
- Missing calibration (`east_metric`, `west_metric`) or stitching will block coordinate alignment
- Wall network preparation (`extract_wall_axes`, `split_intersections`, `weld_endpoints`) is required for accurate position resolution
- Skipping `resolve_door_positions` will prevent publication even with prior steps
- Ensure `source_sheets` are available for stitching operation
- Do not omit `weld_endpoints` as it creates the coordinate network needed for door positioning

Current observations and environment feedback always override this skill.