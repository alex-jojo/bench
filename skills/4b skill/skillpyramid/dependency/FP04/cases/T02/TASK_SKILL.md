# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using the wall network and split axes from the starting stock.

## Possible Strategies
1. **Confirm Inputs**: Verify that `wall_network` and `split_axes` are available in the inventory (both are in starting stock).
2. **Apply Resolution Tool**: Use the `resolve_door_positions` tool to locate door openings in model coordinates.
3. **Validate Output**: Ensure `door_positions` is generated and confirm it meets the deliverable requirements.
4. **Publish Result**: Export the final output using the `publish` tool once all artifacts are validated.

## Retrieved Lessons
- **Sequential Wall/Door Processing**: Follow the order of wall network resolution before door positioning.
- **Dependency-fp04-r05**: Door positions depend on room boundaries and wall modifications, but wall network is already resolved.

## Execution Checklist
1. **Check Inventory**: Confirm `wall_network` and `split_axes` are in the confirmed inventory.
2. **Run Tool**: Execute `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Ensure `door_positions` is in the inventory and matches expected model coordinates.
4. **Publish**: Use `publish` to finalize the deliverable once all checks are complete.

## Cautions
- **Input Availability**: Ensure `wall_network` is fully resolved before attempting door position calculation.
- **Single-Use Processing**: Do not repeat `resolve_door_positions` as it is single-use.
- **Publication Requirements**: Only publish when `door_positions` is confirmed in the inventory and all resources are allocated.

Current observations and environment feedback always override this skill.