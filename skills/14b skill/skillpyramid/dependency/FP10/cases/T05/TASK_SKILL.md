# Wall Opening Fabrication with Prerequisite Preparation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by cutting openings in wall solids, with a prerequisite reuse of wall network and door position preparation.

## Possible Strategies
1. Confirm wall network and door positions are available (via reused preparation workflows)
2. Extrude walls from wall axes to create full-height wall solids
3. Cut openings in wall solids using resolved door positions
4. Verify all required outputs are confirmed in inventory

## Retrieved Lessons
- dependency-fp10-r02: Emphasizes prerequisite wall network and door position preparation before opening cuts
- dependency-fp10-r16: Highlights the need to extrude walls before cutting openings
- dependency-fp10-r18: Shows workflow patterns for wall opening fabrication with reused wall preparation

## Execution Checklist
1. [Inspect] Verify wall_network is available. If not, run `weld_endpoints` to join wall axes and split axes into a network.
2. [Inspect] Verify door_positions are available. If not, run `resolve_door_positions` to locate scheduled openings in model coordinates.
3. [Extrude Walls] Use `extrude_walls` with wall_axes to generate full-height wall_solids.
4. [Cut Openings] Use `cut_openings` with wall_solids and door_positions to create walls_with_openings.
5. [Publish] Only when walls_with_openings is confirmed in inventory, use `publish` to complete the work order.

## Cautions
- Must ensure wall_network and door_positions are available before extruding walls
- Cannot repeat processing steps already in starting_stock (e.g., wall_axes, split_axes)
- Must use `inspect` to verify inventory state before critical operations
- If door_positions are missing, `resolve_door_positions` must be executed before `cut_openings`
- Reordering steps (e.g., cutting before extruding) voids the candidate

Current observations and environment feedback always override this skill.