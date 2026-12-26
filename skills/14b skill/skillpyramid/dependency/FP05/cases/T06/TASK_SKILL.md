# Door Position Calibration Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Coordinate-resolution task to generate door_positions by assembling drawing fragments and constructing a wall network for spatial context.

## Possible Strategies
1. Stitch drawing fragments into a unified plan
2. Extract and process wall axes
3. Construct wall network
4. Resolve door positions using the network

## Retrieved Lessons
- Coordinates door position calibration with wall network reuse (dependency-fp05-r01)
- Emphasizes wall network construction as prerequisite (dependency-fp05-r11)
- Directly references resolve_door_positions with wall network context (dependency-fp05-r15)

## Execution Checklist
1. Confirm starting_stock contains east_metric, west_metric, and source_sheets
2. Stitch fragments into unified plan using stitch_sheets
3. Extract wall axes across the plan using extract_wall_axes
4. Split axes at crossings using split_intersections
5. Join endpoints into wall network using weld_endpoints
6. Locate scheduled openings in model coordinates using resolve_door_positions
7. Verify door_positions is in available_outputs
8. Use publish tool when door_positions is confirmed

## Cautions
- Ensure wall network is fully constructed before resolving positions
- Avoid redundant calibration steps as east/west metrics are already provided
- Verify assembled_plan is correctly formed from source_sheets
- Cannot proceed to publication without confirmed door_positions in inventory

Current observations and environment feedback always override this skill.