# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate door openings within wall structures using predefined axes and intersection data.

## Possible Strategies
1. Verify availability of wall_axes and split_axes from starting stock
2. Execute resolve_door_positions tool with available wall axes and split intersections
3. Generate door_positions output for subsequent processing

## Retrieved Lessons
- resolve-door-positions: Directly produces door_positions when wall_axes and split_axes are available
- dependency-fp03-r06: Validates input requirements for door position calculation
- dependency-fp03-r18: Ensures sequential processing of wall axes and split intersections

## Execution Checklist
1. [inspect] Confirm availability of wall_axes and split_axes in current inventory
2. [resolve_door_positions] Execute tool when wall_axes and split_axes are confirmed
3. [publish] Finalize deliverable after door_positions is confirmed in inventory

## Cautions
- Ensure wall_axes and split_axes are from confirmed inventory
- Avoid redundant processing of completed steps
- Verify door_positions is produced before proceeding to next operations
- If wall_solids are unavailable, door position calculation may fail

Current observations and environment feedback always override this skill.