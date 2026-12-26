# Resolve Door Positions Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates (`door_positions`) by assembling the drawing, processing wall axes, and leveraging a connected wall network.

## Possible Strategies
1. Assemble source sheets into a unified plan using `stitch_sheets`
2. Extract wall axes with `extract_wall_axes`
3. Split intersections at crossings with `split_intersections`
4. Weld endpoints to form a connected wall network with `weld_endpoints`
5. Locate door positions in model coordinates using `resolve_door_positions`

## Retrieved Lessons
- **dependency-fp05-r15**: Requires a prepped wall network (`wall_network`) before resolving door positions
- **dependency-fp05-r05**: Confirms wall network preparation is a prerequisite for door position resolution
- **dependency-fp05-r11**: Shows that assembled_plan is required for door position resolution when source sheets are available

## Execution Checklist
1. Confirm `source_sheets` are available in starting_stock
2. Execute `stitch_sheets` to produce `assembled_plan` if not already present
3. Run `extract_wall_axes` to generate wall axes data
4. Use `split_intersections` to process wall axis crossings
5. Execute `weld_endpoints` to create connected wall network (`wall_network`)
6. Verify `wall_network` is confirmed in available_outputs
7. Execute `resolve_door_positions` to generate `door_positions`
8. Confirm `door_positions` is present in available_outputs
9. Use `publish` to submit deliverable when all requirements are met

## Cautions
- Ensure wall network is fully prepared before attempting resolution
- Avoid repeating processing steps that have already been completed
- Verify that all required inputs (source_sheets, assembled_plan) are available
- Do not execute `resolve_door_positions` without a confirmed wall network
- Publication requires `door_positions` to be in confirmed inventory

Current observations and environment feedback always override this skill.