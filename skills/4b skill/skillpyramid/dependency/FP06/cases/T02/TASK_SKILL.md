# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using pre-existing wall axis data and assembled plan fragments.

## Possible Strategies
1. Leverage existing wall axes (split_axes, wall_axes) and assembled plan (assembled_plan) to locate door openings.
2. Use the resolve_door_positions tool to generate door_positions artifact.
3. Confirm all required outputs are available before publishing.

## Retrieved Lessons
- dependency-fp06-r09: resolve_door_positions was successfully executed, producing door_positions as a confirmed output.
- dependency-fp06-r10: required output validation depends on sequential processing of wall axes and assembled plan.
- dependency-fp06-r17: door_positions is a critical output for final publication.

## Execution Checklist
1. Inspect available_outputs to confirm wall_axes, split_axes, and assembled_plan are present.
2. Execute `resolve_door_positions` to generate door_positions.
3. Verify door_positions is in confirmed inventory.
4. Use `publish` to submit the deliverable when all requirements are met.

## Cautions
- Ensure wall axes are fully resolved before executing resolve_door_positions.
- Avoid reprocessing completed operations (e.g., split_intersections, weld_endpoints).
- Confirm all required artifacts (door_positions) are in the inventory before publication.

Current observations and environment feedback always override this skill.