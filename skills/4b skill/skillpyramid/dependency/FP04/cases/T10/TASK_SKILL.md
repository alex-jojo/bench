# Resolve Door Positions for Model

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Identify scheduled door openings in model coordinates using available drawing fragments and publish the result.

## Possible Strategies
1. **Inspect Inventory**: Verify if `door_positions` is already available in the current inventory.
2. **Resolve Door Positions**: If `door_positions` is missing, execute the `resolve_door_positions` tool to generate the output.
3. **Publish Result**: Confirm the output is in the inventory and use the `publish` tool to finalize the deliverable.

## Retrieved Lessons
- **inspect**: Check current inventory for existing `door_positions` to avoid redundant processing.
- **resolve_door_positions**: Directly generate the required output by locating scheduled openings in model coordinates.
- **publish**: Only use when all artifacts (including `door_positions`) are confirmed in the inventory.

## Execution Checklist
1. **Inspect Inventory**: Use the `inspect` tool to check available_outputs. If `door_positions` is present, skip to publication.
2. **Resolve Door Positions**: If `door_positions` is missing, run `resolve_door_positions` to generate the output.
3. **Publish Result**: Use the `publish` tool to export the deliverable only when `door_positions` is confirmed in the inventory.

## Cautions
- **Avoid Redundancy**: Do not re-run `resolve_door_positions` if it has already been executed.
- **Inventory Validation**: Ensure `door_positions` is in the inventory before calling `publish`.
- **Single-Use Processing**: Repeating completed steps voids the candidate and ends the order.
- **Publication Dependency**: `publish` is only valid when all required artifacts (e.g., `door_positions`) are confirmed.

Current observations and environment feedback always override this skill.