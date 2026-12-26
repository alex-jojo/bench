# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing plan data from starting_stock, ensuring alignment with wall axes and network.

## Possible Strategies
1. Confirm availability of wall_axes, split_axes, and wall_network from starting_stock.
2. Execute `resolve_door_positions` to map openings to model coordinates.
3. Verify `door_positions` output matches required specifications.
4. Publish the final deliverable once all artifacts are confirmed.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when wall network and axes are available.
- **sequential-floor-plan-construction**: Ensures processing hierarchy (axes → network → openings) aligns with starting_stock data.
- **dependency-fp10-r01**: Validates that door positions are resolved after wall network processing, leveraging existing plan data.

## Execution Checklist
1. **State Check**: Confirm `wall_axes`, `split_axes`, and `wall_network` are in starting_stock.
2. **Action**: Run `resolve_door_positions` to generate `door_positions`.
3. **Verification**: Ensure `door_positions` is in confirmed inventory and matches model coordinates.
4. **Final Step**: Use `publish` to export the deliverable when all requirements are met.

## Cautions
- Ensure starting_stock includes necessary plan data (e.g., `assembled_plan`, `metric_mosaic`).
- Avoid redundant calibrations (e.g., `stitch_sheets` or `calibrate_mosaic`) if starting_stock already contains assembled plans.
- If `door_positions` is missing, recheck wall network/axes alignment before retrying.
- Single-use processing prevents reapplying `resolve_door_positions` after it has run.

Current observations and environment feedback always override this skill.