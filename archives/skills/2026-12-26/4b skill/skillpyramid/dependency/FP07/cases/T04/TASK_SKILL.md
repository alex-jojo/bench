# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using existing wall network data and required processing steps.

## Possible Strategies
1. Use the existing wall network to generate wall solids.
2. Resolve door positions using available axes and network.
3. Cut openings in wall solids to produce the required output.

## Retrieved Lessons
- Extrude walls from network (weld_endpoints → extrude_walls)
- Cut openings in wall solids (extrude_walls → cut_openings)
- Resolve door positions using split axes and network (split_intersections → resolve_door_positions)

## Execution Checklist
1. **Extrude Walls**: If `wall_solids` is not in the inventory, call `extrude_walls` using the available `wall_network`.
2. **Resolve Door Positions**: If `door_positions` is not in the inventory, call `resolve_door_positions` using `split_axes` and `wall_network`.
3. **Cut Openings**: Call `cut_openings` using `wall_solids` (from step 1) and `door_positions` (from step 2).
4. **Publish**: Confirm `walls_with_openings` is in the inventory and call `publish`.

## Cautions
- Ensure `wall_solids` are generated before cutting openings.
- Avoid redundant processing of already completed steps.
- Single-use processing: Once `wall_solids` or `walls_with_openings` are produced, they cannot be reprocessed.
- Verify all required outputs (`walls_with_openings`) are confirmed in the inventory before publishing.

Current observations and environment feedback always override this skill.