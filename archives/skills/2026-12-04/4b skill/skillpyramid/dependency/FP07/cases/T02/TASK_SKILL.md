# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings to model coordinates using existing wall network and axis data.

## Possible Strategies
1. Use the existing wall network and split axes from starting stock to identify door locations.
2. Directly apply the resolve_door_positions tool to generate door positions in model coordinates.
3. Verify output matches required format and confirm in inventory before publishing.

## Retrieved Lessons
- Use resolve_door_positions to directly generate door_positions from available wall network data.
- Leverage starting stock's wall_network and split_axes for structural context.
- Ensure wall network is fully resolved before attempting door position calibration.

## Execution Checklist
1. Confirm wall_network and split_axes are available in starting stock.
2. Execute `resolve_door_positions` to locate door openings in model coordinates.
3. Verify door_positions is added to confirmed inventory.
4. Use `publish` to export deliverable when all requirements are met.

## Cautions
- Do not repeat processing steps already completed in starting stock.
- Ensure no missing inputs before executing resolve_door_positions.
- Only use `publish` when door_positions is confirmed in inventory.
- Avoid unnecessary processing if door positions are already scheduled in source sheets.