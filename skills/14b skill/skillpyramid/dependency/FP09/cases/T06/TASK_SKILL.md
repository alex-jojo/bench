# Door Position Resolution Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates (`door_positions`) by assembling plan fragments, extracting wall axes, and constructing a wall network.

## Possible Strategies
1. Stitch source fragments into an assembled plan
2. Extract and process wall axes into a connected network
3. Resolve door positions using the finalized wall network

## Retrieved Lessons
- **dependency-fp09-r15** confirms `resolve_door_positions` must be executed after `wall_network` is confirmed
- **dependency-fp09-r12** shows calibration of east/west fragments is prerequisite if not already present
- **model-assembly-structural-workflow** establishes sequential dependencies for plan assembly and wall network construction

## Execution Checklist
1. Verify if `assembled_plan` exists in inventory:
   - If not, call `stitch_sheets` using `east_metric` and `west_metric` from starting_stock
2. Call `extract_wall_axes` to define initial wall lines
3. Execute `split_intersections` to handle wall crossings/junctions
4. Use `weld_endpoints` to form a connected `wall_network`
5. Call `resolve_door_positions` to generate `door_positions`
6. Confirm `door_positions` is in inventory before using `publish`

## Cautions
- Avoid repeating calibrations if `east_metric` and `west_metric` already exist in starting_stock
- Ensure wall network is fully constructed before resolving positions
- Monitor work unit consumption during multi-step processing

Current observations and environment feedback always override this skill.