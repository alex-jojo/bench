# Walls with Openings Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver the walls with all scheduled openings cut by ensuring wall solids and door positions are available, then executing the final cut operation.

## Possible Strategies
1. Confirm wall_solids existence via inspect
2. Extrude walls from wall_axes if needed
3. Resolve door positions using wall_solids
4. Cut openings with resolved door positions
5. Submit final output using publish

## Retrieved Lessons
- **wall-network-dependency-workflow**: Requires axis extraction, splitting, and welding to form wall network (already in starting_stock)
- **dependency-fp09-r05**: Valid sequence is extrude_walls → resolve_door_positions → cut_openings
- **dependency-fp09-r09**: Requires assembled_plan and other components to be present in starting_stock

## Execution Checklist
- **Inspect inventory**: Verify wall_axes and split_axes from starting_stock
- **Extrude walls**: If wall_solids not present, execute `extrude_walls` (requires wall_axes)
- **Resolve door positions**: Execute `resolve_door_positions` (requires wall_solids)
- **Cut openings**: Execute `cut_openings` (requires wall_solids and door_positions)
- **Submit deliverable**: When walls_with_openings is in inventory, use `publish`

## Cautions
- Requires wall_axes and split_axes from starting_stock
- Avoid redundant processing of completed operations
- Ensure all required outputs are present before submission
- Monitor remaining calls and work units to avoid exceeding limits
- Do not repeat extrude_walls or resolve_door_positions after initial execution

Current observations and environment feedback always override this skill.