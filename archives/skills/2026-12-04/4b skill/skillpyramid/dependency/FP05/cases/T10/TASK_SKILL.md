# Door Position Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using calibrated drawing fragments, extracted wall axes, and a connected wall network.

## Possible Strategies
1. Calibrate east and west fragments to align with the assembled plan.
2. Stitch fragments into a common frame for unified processing.
3. Extract wall axes and split intersections to define wall network boundaries.
4. Weld endpoints to form a coherent wall network.
5. Resolve door positions using the finalized wall network and axes.
6. Publish the deliverable once door positions are confirmed.

## Retrieved Lessons
- **Calibration and Stitching**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to prepare fragments, then `stitch_sheets` to create an assembled plan (dependency-fp05-r11).
- **Wall Network Preparation**: Extract wall axes (`extract_wall_axes`), split intersections (`split_intersections`), and weld endpoints (`weld_endpoints`) to form a connected wall network (dependency-fp05-r01).
- **Door Position Resolution**: Apply `resolve_door_positions` after ensuring wall axes and split axes are available (dependency-fp05-r11).

## Execution Checklist
1. **Calibrate Fragments**: 
   - `calibrate_east_sheet` (produces `east_metric`)
   - `calibrate_west_sheet` (produces `west_metric`)
2. **Stitch Sheets**: 
   - `stitch_sheets` (produces `assembled_plan`)
3. **Extract Wall Axes**: 
   - `extract_wall_axes` (produces `wall_axes`)
4. **Split Intersections**: 
   - `split_intersections` (produces `split_axes`)
5. **Weld Endpoints**: 
   - `weld_endpoints` (produces `wall_network`)
6. **Resolve Door Positions**: 
   - `resolve_door_positions` (produces `door_positions`)
7. **Publish**: 
   - `publish` (requires `door_positions` in `available_outputs`)

## Cautions
- Ensure all prerequisites (calibrated sheets, wall axes, wall network) are completed before resolving door positions.
- Monitor work units and remaining calls to avoid exceeding limits.
- If `wall_axes` or `split_axes` are missing, the `resolve_door_positions` step will fail.
- Do not repeat completed operations (e.g., `weld_endpoints` already executed).
- If `assembled_plan` is already available in starting stock, calibration steps may be skipped.