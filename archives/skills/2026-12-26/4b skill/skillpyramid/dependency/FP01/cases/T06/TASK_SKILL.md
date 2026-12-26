# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and wall data.

## Possible Strategies
1. Stitch east/west fragments into an assembled plan using `stitch_sheets`.
2. Extract wall axes from the assembled plan using `extract_wall_axes`.
3. Split axes at intersections using `split_intersections`.
4. Weld endpoints into a wall network using `weld_endpoints`.
5. Resolve door positions using the wall network and split axes via `resolve_door_positions`.
6. Publish the final output once all required artifacts are confirmed.

## Retrieved Lessons
- **stitch_sheets**: Assembles east/west fragments into a common frame.
- **extract_wall_axes**: Extracts wall axes from the assembled plan.
- **split_intersections**: Prepares axes for wall network creation.
- **weld_endpoints**: Forms a coherent wall network.
- **resolve_door_positions**: Locates openings in model coordinates.

## Execution Checklist
1. Confirm `east_metric` and `west_metric` are available (starting stock).
2. Run `stitch_sheets` to create `assembled_plan`.
3. Run `extract_wall_axes` to generate `wall_axes`.
4. Run `split_intersections` to produce `split_axes`.
5. Run `weld_endpoints` to form `wall_network`.
6. Run `resolve_door_positions` using `wall_network` and `split_axes`.
7. Verify `door_positions` is in the confirmed inventory.
8. Use `publish` to finalize the deliverable.

## Cautions
- Ensure calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) are complete before assembling fragments.
- Verify `wall_axes` and `split_axes` are available before resolving door positions.
- Do not reuse completed tools or inputs; all steps must be applied in sequence.
- If `door_positions` is missing, recheck the order of `weld_endpoints` and `resolve_door_positions`.
- Publication is only valid when all required outputs (`door_positions`) are confirmed in the inventory.