# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by aligning scheduled door openings with the wall network and axis data available in the starting stock.

## Possible Strategies
1. Confirm availability of wall network (`wall_network`) and wall axes (`wall_axes`) from starting stock.
2. Use `resolve_door_positions` to map door openings to model coordinates.
3. Validate output presence before publishing.

## Retrieved Lessons
- **sequential-floor-wall-construction**: Wall axes and network must be aligned before resolving door positions.
- **dependency-fp02-r01**: Calibration of the mosaic (`calibrate_mosaic`) ensures fragment alignment, which is already implied by the starting stock.
- **dependency-fp02-r07**: `resolve_door_positions` is the only tool that explicitly produces `door_positions`, making it critical for this task.

## Execution Checklist
1. **Inspect** the current inventory to confirm `wall_network`, `wall_axes`, and `split_axes` are available (already in starting stock).
2. **Call `resolve_door_positions`** to generate `door_positions` using the wall network and axis data.
3. **Verify** that `door_positions` is added to the confirmed inventory.
4. **Publish** the deliverable only when `door_positions` is confirmed in the inventory.

## Cautions
- Do not recalibrate already calibrated sheets (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`) as `metric_mosaic` from `calibrate_mosaic` is already in the starting stock.
- Ensure `wall_network` is fully connected before resolving door positions.
- Avoid missing the `resolve_door_positions` step, as it is the only way to generate the required output.

Current observations and environment feedback always override this skill.