# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using the assembled plan and metric mosaic.

## Possible Strategies
1. Confirm availability of `assembled_plan` and `metric_mosaic` from starting stock.
2. Execute `resolve_door_positions` to extract door positions.
3. Verify `door_positions` is produced.
4. Call `publish` to finalize the deliverable.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions`, the required output.
- **calibrate_mosaic**: Aligns plan data for accurate positioning, though `metric_mosaic` is already available.
- **stitch_sheets**: Creates `assembled_plan`, which is pre-available in starting stock.

## Execution Checklist
1. Confirm `assembled_plan` and `metric_mosaic` are in available_outputs.
2. Execute `resolve_door_positions` to generate `door_positions`.
3. Verify `door_positions` is in available_outputs.
4. Call `publish` to submit the deliverable.

## Cautions
- Ensure `wall_solids` and `wall_axes` are available for accurate door positioning, though they are not in starting stock.
- Avoid reprocessing completed steps (e.g., `resolve_door_positions`).
- If `door_positions` is missing, the `publish` tool will fail, requiring re-execution of `resolve_door_positions`.
- The task succeeds only when all required artifacts (`door_positions`) are confirmed in the inventory.