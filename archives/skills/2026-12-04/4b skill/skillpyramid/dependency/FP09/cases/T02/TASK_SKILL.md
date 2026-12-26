# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using existing wall network and axis data from the starting stock.

## Possible Strategies
1. Verify the presence of required wall network and split axes data from starting stock.
2. Execute the `resolve_door_positions` tool to generate door positions in model coordinates.
3. Confirm the output is validated in the inventory before publication.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Emphasizes sequential processing of wall networks and axes for accurate door positioning.
- **dependency-fp09-r14**: Confirms that `split_intersections` and `weld_endpoints` must precede `resolve_door_positions`.
- **dependency-fp09-r12**: Validates that `resolve_door_positions` is the required tool for generating `door_positions` when `assembled_plan`, `east_metric`, and `west_metric` are available.

## Execution Checklist
1. **Inspect inventory** to confirm `wall_network` and `split_axes` are present (both are in starting stock).
2. **Execute `resolve_door_positions`** to generate `door_positions` in model coordinates.
3. **Inspect again** to confirm `door_positions` is in `available_outputs`.
4. **Publish** the deliverable only when `door_positions` is confirmed in the inventory.

## Cautions
- Ensure `wall_network` and `split_axes` are present before invoking `resolve_door_positions`; missing inputs invalidate the output.
- Processing is single-use: repeating `resolve_door_positions` or missing intermediate steps voids the candidate.
- `publish` is only valid after all required outputs (including `door_positions`) are confirmed in the inventory.
- Do not skip `split_intersections` or `weld_endpoints` as they are prerequisites for accurate door positioning.