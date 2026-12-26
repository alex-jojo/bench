# Door Position Resolution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using pre-assembled plan data artifacts

## Possible Strategies
Leverage existing plan preparation outputs (split_axes, wall_network) to directly resolve door positions without reprocessing plan calibration steps

## Retrieved Lessons
- plan-preparation-workflow provides essential split_axes and wall_network artifacts required for door position resolution
- dependency-fp01-r10 demonstrates successful door position delivery using pre-assembled plan components
- dependency-fp01-r17 confirms that wall network data is prerequisite for door position resolution

## Execution Checklist
1. Confirm presence of split_axes and wall_network in starting_stock
2. Execute resolve_door_positions to generate door_positions
3. Verify door_positions is in confirmed inventory
4. Submit via publish when door_positions is confirmed

## Cautions
- Do not reprocess plan calibration steps (stitch_sheets, calibrate_east/west_sheet) as they are already in starting_stock
- Ensure resolve_door_positions is called only after confirming all required plan data is present
- Verify door_positions is the sole required output before final submission

Current observations and environment feedback always override this skill.