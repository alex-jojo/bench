# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using the assembled plan and metric mosaic.

## Possible Strategies
1. Confirm the availability of `assembled_plan` and `metric_mosaic` from the starting stock.
2. Execute the `resolve_door_positions` tool to generate `door_positions`.
3. Publish the result using the `publish` tool when all required outputs are confirmed.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when provided with a valid plan state.
- **calibrate_mosaic**: Ensures alignment between the assembled plan and metric mosaic, which is already satisfied by the starting stock.

## Execution Checklist
1. **Check Inventory**: Confirm `assembled_plan` and `metric_mosaic` are available in the current inventory.
2. **Execute Tool**: Run `resolve_door_positions` to generate `door_positions`.
3. **Validate Output**: Ensure `door_positions` is confirmed in the inventory.
4. **Publish**: Use `publish` to finalize the deliverable when all artifacts are in place.

## Cautions
- Avoid repeating prior door processing steps to prevent voiding the candidate.
- Validate that `assembled_plan` and `metric_mosaic` match the required plan state before executing `resolve_door_positions`.
- If `door_positions` is already present in the inventory, skip processing to save work units.
- The `publish` tool must be used only when all required outputs (`door_positions`) are confirmed.

Current observations and environment feedback always override this skill.