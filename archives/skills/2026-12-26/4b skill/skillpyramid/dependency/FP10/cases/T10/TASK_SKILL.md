# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using wall solids and axes data from the starting stock and prior processing.

## Possible Strategies
1. Confirm wall_solids and wall_axes are available from starting_stock or prior steps
2. Call `resolve_door_positions` to generate door_positions
3. Publish when door_positions is confirmed in the inventory

## Retrieved Lessons
- `resolve_door_positions` directly produces the required output
- `stitch_sheets` provides context for assembled plan alignment
- `calibrate_mosaic` ensures coordinate system consistency

## Execution Checklist
1. Confirm `wall_solids` and `wall_axes` are available in the inventory
2. Execute `resolve_door_positions` to generate `door_positions`
3. Verify `door_positions` is in the confirmed inventory
4. Call `publish` when all requirements are met

## Cautions
- Ensure wall_solids and wall_axes are available before calling resolve_door_positions
- Avoid redundant calibration steps (e.g., calibrate_mosaic if assembled_plan is already in starting_stock)
- Single-use processing: Do not repeat resolve_door_positions after it has been executed
- Resource constraints: Work units are limited, so prioritize essential steps

Current observations and environment feedback always override this skill.