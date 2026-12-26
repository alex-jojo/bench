# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using calibration, axis extraction, and wall network processing tools.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system.
2. Stitch fragments into a unified plan to align wall axes.
3. Extract wall axes and split intersections to define wall connections.
4. Weld endpoints to create a coherent wall network.
5. Resolve door positions using model coordinates derived from calibrated fragments.

## Retrieved Lessons
- **Sequential Workflow**: Follow the order of calibration → stitching → axis extraction → intersection splitting → endpoint welding → door resolution.
- **Critical Dependency**: `resolve_door_positions` requires calibrated fragments and validated wall networks.
- **Single-Use Rule**: Repeating calibration or wall processing steps voids the candidate.

## Execution Checklist
1. **Calibrate East Sheet**: Use `calibrate_east_sheet` to produce `east_metric`.
2. **Calibrate West Sheet**: Use `calibrate_west_sheet` to produce `west_metric`.
3. **Stitch Sheets**: Use `stitch_sheets` to create `assembled_plan`.
4. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes`.
5. **Split Intersections**: Use `split_intersections` to produce `split_axes`.
6. **Weld Endpoints**: Use `weld_endpoints` to create `wall_network`.
7. **Resolve Door Positions**: Use `resolve_door_positions` to generate `door_positions`.
8. **Publish**: Use `publish` only when `door_positions` is confirmed in `available_outputs`.

## Cautions
- Missing calibration steps (e.g., uncalibrated sheets) voids the candidate.
- Invalid inputs to `resolve_door_positions` (e.g., unaligned axes) prevent output generation.
- Repeating completed processing (e.g., `weld_endpoints`) permanently voids the candidate.
- Always verify `door_positions` is present in `available_outputs` before publishing.