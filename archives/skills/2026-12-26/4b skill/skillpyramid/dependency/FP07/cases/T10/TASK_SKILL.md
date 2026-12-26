# Resolve Door Positions from Sheets

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using calibrated drawing fragments and wall axes.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system.
2. Stitch fragments into an assembled plan for unified analysis.
3. Extract wall axes to define structural boundaries.
4. Use wall axes and network to locate door openings.

## Retrieved Lessons
- **calibrate_east_sheet**: Establishes east fragment metrics.
- **calibrate_west_sheet**: Establishes west fragment metrics.
- **stitch_sheets**: Combines fragments into a unified plan.
- **extract_wall_axes**: Defines wall boundaries across the plan.
- **resolve_door_positions**: Locates door openings in model coordinates.

## Execution Checklist
1. **Calibrate East Sheet**: Call `calibrate_east_sheet` to produce `east_metric`.
2. **Calibrate West Sheet**: Call `calibrate_west_sheet` to produce `west_metric`.
3. **Stitch Sheets**: Use `stitch_sheets` to generate `assembled_plan`.
4. **Extract Wall Axes**: Run `extract_wall_axes` on `assembled_plan` to get `wall_axes`.
5. **Resolve Door Positions**: Execute `resolve_door_positions` with `wall_axes` to produce `door_positions`.
6. **Publish**: Confirm `door_positions` is in available_outputs and call `publish`.

## Cautions
- Ensure source sheets are calibrated before stitching.
- Wall axes must exist for door position resolution.
- Do not skip calibration steps; missing metrics invalidate stitching.
- Single-use processing: Once `door_positions` is generated, it cannot be reprocessed.
- Verify all outputs (`door_positions`) are confirmed in available_outputs before publishing.