# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing wall network and split axes data to generate `door_positions`.

## Possible Strategies
1. **Leverage Existing Data**: Use the pre-existing `wall_network` and `split_axes` from the starting stock to avoid redundant processing.
2. **Sequential Processing**: Follow the validated workflow from `dependency-fp11-r12` and `floor-plan-construction-pattern-workflow` to ensure compatibility with the environment's constraints.
3. **Coordinate Validation**: Confirm that the wall network is fully connected and axis splits align with the wall network before executing door position resolution.

## Retrieved Lessons
- **dependency-fp11-r12**: Validated the sequence of `extract_wall_axes`, `split_intersections`, `weld_endpoints`, `trace_rooms`, and `resolve_door_positions` for accurate coordinate resolution.
- **dependency-fp11-r14**: Emphasized the necessity of using `wall_network` and `split_axes` to avoid missing critical dependencies in model coordinate processing.
- **floor-plan-construction-pattern-workflow**: Provided a structured approach to ensure all prerequisite steps (e.g., axis splitting, wall network creation) are completed before resolving door positions.

## Execution Checklist
1. **Inspect Inventory**: Confirm `wall_network` and `split_axes` are available in the current `available_outputs`.
2. **Execute Resolution**: Call `resolve_door_positions` to generate `door_positions` in model coordinates.
3. **Validate Output**: Inspect the inventory to ensure `door_positions` is confirmed in `available_outputs`.
4. **Publish Deliverable**: Use `publish` to export the final deliverable only when all artifacts (including `door_positions`) are validated.

## Cautions
- **Wall Network Connectivity**: Ensure the `wall_network` is fully connected and consistent with `split_axes` before resolving door positions. Disconnected networks may lead to incorrect coordinates.
- **Axis Alignment**: Verify that `split_axes` match the wall network to prevent misalignment in door positioning.
- **Single-Use Processing**: Do not repeat or skip critical steps (e.g., `resolve_door_positions`) as this voids the candidate and ends the order.
- **Inventory Dependency**: If `wall_network` or `split_axes` are missing, the skill cannot proceed, and the agent must address the missing prerequisites first.

Current observations and environment feedback always override this skill.