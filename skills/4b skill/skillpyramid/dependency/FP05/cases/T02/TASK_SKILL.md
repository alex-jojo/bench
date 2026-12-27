# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing wall axes and split axes data to generate door_positions.

## Possible Strategies
1. Use the `resolve_door_positions` tool with available wall_axes and split_axes inputs.
2. Verify that required inputs (wall_axes, split_axes) are present in the inventory.
3. Execute the tool to produce door_positions, which are then ready for publication.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces the required output `door_positions`.
- **split_axes**: Required input context for resolving door positions.
- **wall_axes**: Required input context for resolving door positions.

## Execution Checklist
- **Check Availability**: Confirm that `wall_axes` and `split_axes` are in the confirmed inventory.
- **Execute Tool**: Call `resolve_door_positions` with the available inputs to generate `door_positions`.
- **Verify Output**: Ensure `door_positions` is added to the inventory.
- **Publication Check**: Use `publish` only when `door_positions` and all other required artifacts are confirmed.

## Cautions
- Cannot repeat already completed processing (e.g., `resolve_door_positions`).
- Ensure `wall_axes` and `split_axes` are available before initiating the tool.
- If `door_positions` is already present, no action is needed.
- The `publish` tool can only be used when all required artifacts (including `door_positions`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.