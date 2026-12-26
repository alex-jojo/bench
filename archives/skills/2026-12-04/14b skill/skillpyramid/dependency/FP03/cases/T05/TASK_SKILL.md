# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to produce `walls_with_openings` by extruding walls and cutting scheduled openings, reusing available processed axes and calibration data.

## Possible Strategies
1. Confirm wall_network exists via welding split_axes
2. Extrude walls to create solids
3. Resolve door positions using room boundaries
4. Cut openings into wall solids
5. Publish when walls_with_openings is confirmed

## Retrieved Lessons
- **dependency-fp03-r17** confirms cut_openings must follow extrude_walls and uses shared floor slab workflows
- **dependency-fp03-r04** establishes extrusion precedes cutting and relies on shared calibration/processing steps
- **calibrate-stitch-process-axes-trace-build** validates axes processing is prerequisite for wall network generation

## Execution Checklist
1. Check if `wall_network` exists in inventory (from weld_endpoints on split_axes)
2. If missing, execute `weld_endpoints` using available `split_axes`
3. Generate `wall_solids` via `extrude_walls` (requires wall_network)
4. Resolve door positions using `resolve_door_positions` (requires room_boundaries)
5. Cut openings in wall_solids using `cut_openings` (requires door_positions)
6. Confirm `walls_with_openings` is in inventory before using `publish`

## Cautions
- Never reuse completed operations (check episode_completed_operations)
- Ensure wall_network is generated before extrusion
- Verify door_positions are resolved before cutting
- Do not attempt to reprocess already-completed steps like calibrate_east_sheet or stitch_sheets
- If wall_solids or door_positions are already present, validate they match current workflow requirements

Current observations and environment feedback always override this skill.