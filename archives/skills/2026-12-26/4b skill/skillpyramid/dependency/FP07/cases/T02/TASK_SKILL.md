# Resolve Door Positions and Publish

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates and publish the result as the deliverable.

## Possible Strategies
Use the `resolve_door_positions` tool to locate door openings in model coordinates, then publish the result once the required output is confirmed in the inventory.

## Retrieved Lessons
- `resolve_door_positions`: Locates each scheduled opening in model coordinates using wall axes and network.
- `publish`: Exports the requested deliverable and ends the work order when all artifacts are confirmed.

## Execution Checklist
1. **Check Inputs**: Ensure `split_axes` and `wall_network` are available in the confirmed inventory (both are present in starting_stock).
2. **Run `resolve_door_positions`**: Execute the tool to generate `door_positions`.
3. **Verify Output**: Confirm `door_positions` is in the available_outputs after processing.
4. **Publish**: Use the `publish` tool to deliver the result once all artifacts are validated.

## Cautions
- **Input Dependency**: If `split_axes` or `wall_network` are missing, the process cannot proceed. These are already available in the starting_stock.
- **Single-Use Processing**: Once `door_positions` is generated, it cannot be reprocessed.
- **Publish Timing**: `publish` must be called only after `door_positions` is confirmed in the inventory. Do not submit until all required outputs are validated.

Current observations and environment feedback always override this skill.