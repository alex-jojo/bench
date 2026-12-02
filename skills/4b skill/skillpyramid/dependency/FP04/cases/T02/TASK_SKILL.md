# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform spatial analysis to generate door_positions by leveraging existing wall axes and network data.

## Possible Strategies
1. Use `resolve_door_positions` to map scheduled openings to model coordinates.
2. Confirm the output is generated using available wall_axes and wall_network.
3. Publish the result once all artifacts are confirmed.

## Retrieved Lessons
- **resolve_door_positions**: Directly generates `door_positions` when provided with wall_axes and wall_network.
- **wall_network**: Provides spatial context for locating door openings.
- **split_axes**: Serves as a coordinate reference for model alignment.

## Execution Checklist
1. **Call `resolve_door_positions`**: Use the available `wall_axes` and `wall_network` to generate `door_positions`.
2. **Verify Output**: Confirm `door_positions` is in the confirmed inventory.
3. **Publish**: Execute `publish` when all required artifacts (including `door_positions`) are present.

## Cautions
- Ensure `wall_axes` and `wall_network` are available before calling `resolve_door_positions`.
- Do not repeat processing steps; each tool is single-use.
- If `door_positions` is not generated, recheck input availability or consider alternative workflows.