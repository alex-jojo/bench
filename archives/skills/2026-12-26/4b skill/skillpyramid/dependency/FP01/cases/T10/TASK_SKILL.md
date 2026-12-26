# Resolve Door Positions for Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and wall network data.

## Possible Strategies
1. Calibrate east and west fragments to align coordinate systems
2. Stitch fragments into a common frame
3. Extract wall axes and split intersections
4. Weld endpoints into a coherent wall network
5. Use wall network and split axes to resolve door positions
6. Publish when door_positions is confirmed

## Retrieved Lessons
- **building-floor-plan-model**: Sequential tool application for floor plan development
- **dependency-fp01-r14**: Scheduled door processing requires calibration, stitching, and axis resolution
- **dependency-fp01-r11**: Required output alignment through tool sequence

## Execution Checklist
1. [Calibrate east fragment] `calibrate_east_sheet` (produces east_metric)
2. [Calibrate west fragment] `calibrate_west_sheet` (produces west_metric)
3. [Stitch fragments] `stitch_sheets` (produces assembled_plan)
4. [Extract wall axes] `extract_wall_axes` (produces wall_axes)
5. [Split intersections] `split_intersections` (produces split_axes)
6. [Weld endpoints] `weld_endpoints` (produces wall_network)
7. [Resolve door positions] `resolve_door_positions` (requires wall_network and split_axes)
8. [Verify output] Confirm `door_positions` in available_outputs
9. [Publish] `publish` (only when all required artifacts are confirmed)

## Cautions
- Calibration steps must complete before door position resolution
- Missing calibration steps void the candidate
- Invalid inputs to `resolve_door_positions` will fail
- Publication is only valid when all required outputs (door_positions) are confirmed
- Reuse starting stock (source_sheets) without redundant processing
- Single-use processing rules apply to all steps