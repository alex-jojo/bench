# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using existing wall axes and split axes from the starting stock.

## Possible Strategies
1. Inspect current inventory for required inputs (split_axes, wall_axes)
2. Execute resolve_door_positions tool to generate door_positions
3. Verify door_positions output is in confirmed inventory
4. Publish deliverable when all requirements are met

## Retrieved Lessons
- resolve_door_positions (direct output of door_positions)
- split_intersections (axis processing for door positioning)
- extract_wall_axes (spatial reference for model coordinates)

## Execution Checklist
1. [Inspect] Confirm split_axes and wall_axes are available in current inventory
2. [Resolve] Execute `resolve_door_positions` to generate door_positions
3. [Verify] Check that door_positions is in confirmed_outputs
4. [Publish] Use `publish` when all required artifacts are confirmed

## Cautions
- Ensure wall_axes and split_axes are available before executing resolve_door_positions
- Avoid redundant calibrations (e.g., calibrate_east_sheet or calibrate_west_sheet) if metric_mosaic is already in starting stock
- Do not repeat processing operations that have already been completed
- Verify that door_positions is the only missing output before publishing

Current observations and environment feedback always override this skill.