# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using calibrated drawing fragments (east_metric and west_metric) to generate the required output `door_positions`.

## Possible Strategies
1. Use the `resolve_door_positions` tool directly, as it is explicitly designed to locate scheduled openings in model coordinates.
2. Leverage pre-calibrated east/west metric sheets (from starting stock) to avoid redundant calibration steps.
3. Verify that `door_positions` appears in `available_outputs` before proceeding to publication.

## Retrieved Lessons
- **resolve_door_positions**: Directly generates `door_positions` when provided with a validated wall network.
- **calibrate_east_sheet** and **calibrate_west_sheet**: Not required here since `east_metric` and `west_metric` are already in starting stock.
- **floor-plan-modeling-sequence**: Confirms that door positioning depends on validated wall axes and network structures.

## Execution Checklist
1. **Confirm Inputs**: Ensure `east_metric` and `west_metric` are available in `available_outputs` (they are, per starting stock).
2. **Execute Operation**: Call `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Check that `door_positions` is in `available_outputs` after execution.
4. **Publish**: Use `publish` only when all required outputs (`door_positions`) are confirmed in the inventory.

## Cautions
- Avoid redundant calibration steps (e.g., `calibrate_east_sheet`/`calibrate_west_sheet`) since metrics are already provided.
- Ensure no missing dependencies before calling `resolve_door_positions` (e.g., validated wall network from `weld_endpoints`/`split_axes`).
- If `door_positions` is not in `available_outputs`, recheck input availability or consider alternative workflows (e.g., direct extraction from `assembled_plan`).

Current observations and environment feedback always override this skill.