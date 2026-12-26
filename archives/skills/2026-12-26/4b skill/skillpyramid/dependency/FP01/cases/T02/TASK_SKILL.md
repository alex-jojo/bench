# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using preprocessed wall axes and split axes data, ensuring alignment with the architectural model's coordinate system.

## Possible Strategies
1. Confirm availability of wall axes (`wall_axes`) and split axes (`split_axes`) from starting stock.
2. Execute `resolve_door_positions` to generate `door_positions` using the wall network and split axes.
3. Verify `door_positions` is in the confirmed inventory before publishing.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when wall axes and wall network are available.
- **split_intersections**: Generates `split_axes` for wall axis processing.
- **weld_endpoints**: Creates `wall_network` from split axes, critical for door position resolution.

## Execution Checklist
1. **Inspect** to confirm `wall_axes` and `split_axes` are available in the inventory.
2. **Resolve door positions** using `resolve_door_positions` (no additional inputs required beyond starting stock).
3. **Publish** only when `door_positions` is confirmed in the inventory and all required outputs are validated.

## Cautions
- Ensure `wall_axes` and `split_axes` are already processed (they are available in starting stock).
- Check work units and calls before executing `resolve_door_positions` (sufficient resources are available).
- Avoid reusing completed tools or missing inputs, as this voids the candidate and ends the order.
- Publication is conditional on all required artifacts (`door_positions`) being confirmed in the inventory.

Current observations and environment feedback always override this skill.