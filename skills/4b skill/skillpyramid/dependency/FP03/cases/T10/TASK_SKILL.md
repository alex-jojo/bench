# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates by aligning scheduled openings with wall axes and split intersections.

## Possible Strategies
1. Calibrate east and west fragments to create metric data
2. Stitch fragments into a common frame
3. Extract wall axes from the plan
4. Split axes at intersections for precise alignment
5. Use resolved axes to determine door positions in model coordinates

## Retrieved Lessons
- **resolve-door-positions**: Aligns doors with wall axes and split intersections
- **dependency-fp03-r18**: Requires sequential processing of wall axes and split intersections
- **dependency-fp03-r06**: Ensures explicit generation of door positions when inputs are available

## Execution Checklist
1. Verify source sheets are available in the inventory
2. [execute tool: calibrate_east_sheet] to produce east_metric
3. [execute tool: calibrate_west_sheet] to produce west_metric
4. [execute tool: stitch_sheets] to create assembled_plan
5. [execute tool: extract_wall_axes] to generate wall_axes
6. [execute tool: split_intersections] to create split_axes
7. [execute tool: resolve_door_positions] when wall_axes and split_axes are confirmed
8. Verify door_positions is produced in the inventory
9. [execute tool: publish] when all required artifacts (door_positions, wall_solids, etc.) are confirmed

## Cautions
- Cannot repeat completed processing operations
- Ensure wall_axes and split_axes are available before resolving doors
- If wall_solids are missing, resolve_door_positions cannot be executed
- Publication requires all artifacts to be in confirmed inventory
- Repeating steps with missing inputs voids the candidate
- Always verify outputs are confirmed before proceeding