# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated architectural data and existing wall networks.

## Possible Strategies
1. Confirm calibrated sheets (`metric_mosaic`) are available from starting stock.
2. Verify wall axes (`wall_axes`) and split axes (`split_axes`) are present.
3. Execute `resolve_door_positions` to generate door coordinates.
4. Publish when `door_positions` is confirmed in the inventory.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when wall data is available.
- **stitch_sheets**: Ensures fragment alignment via `assembled_plan` and `metric_mosaic`.
- **calibrate_mosaic**: Aligns fragments implicitly through `metric_mosaic` in starting stock.

## Execution Checklist
1. **Inspect inventory**: Confirm `wall_axes` and `split_axes` are available (from `extract_wall_axes` and `split_intersections`).
2. **Check calibration**: Verify `metric_mosaic` is present (from `calibrate_mosaic` in starting stock).
3. **Run resolution**: Execute `resolve_door_positions` to generate `door_positions`.
4. **Validate output**: Ensure `door_positions` is in confirmed inventory.
5. **Publish**: Use `publish` when all artifacts are confirmed.

## Cautions
- Do not repeat calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) if `metric_mosaic` is already in starting stock.
- Avoid redundant wall processing (e.g., `cut_openings`) if `walls_with_openings` is not required for this task.
- Verify `wall_axes` and `split_axes` are available before resolving door positions to prevent invalid operations.
- If `door_positions` is already in inventory, skip resolution and proceed to publication.

Current observations and environment feedback always override this skill.