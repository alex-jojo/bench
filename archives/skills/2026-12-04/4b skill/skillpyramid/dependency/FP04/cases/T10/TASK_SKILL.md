# Resolve Door Positions Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform spatial analysis to determine scheduled door positions in model coordinates using calibrated fragments, assembled plans, and wall networks.

## Possible Strategies
1. Calibrate east and west fragments to establish a common coordinate system.
2. Stitch fragments into a unified plan.
3. Extract wall axes and split intersections to define spatial relationships.
4. Weld endpoints to create a continuous wall network.
5. Extrude walls to generate solid wall structures.
6. Resolve scheduled openings in model coordinates.

## Retrieved Lessons
- **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to align fragments.
- **Assemble plan**: Use `stitch_sheets` to combine fragments into an assembled plan.
- **Extract axes**: Use `extract_wall_axes` to define wall alignment.
- **Split intersections**: Use `split_intersections` to prepare wall network inputs.
- **Weld endpoints**: Use `weld_endpoints` to connect wall segments.
- **Extrude walls**: Use `extrude_walls` to create solid walls.
- **Resolve doors**: Use `resolve_door_positions` to locate openings.

## Execution Checklist
1. **Calibrate fragments**: 
   - Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce `east_metric` and `west_metric`.
2. **Stitch fragments**: 
   - Use `stitch_sheets` to generate `assembled_plan` from `east_metric` and `west_metric`.
3. **Extract wall axes**: 
   - Run `extract_wall_axes` to produce `wall_axes`.
4. **Split intersections**: 
   - Use `split_intersections` to generate `split_axes`.
5. **Weld endpoints**: 
   - Run `weld_endpoints` to create `wall_network`.
6. **Extrude walls**: 
   - Use `extrude_walls` to generate `wall_solids`.
7. **Resolve door positions**: 
   - Run `resolve_door_positions` to produce `door_positions`.
8. **Publish result**: 
   - Use `publish` to submit `door_positions` when confirmed in `available_outputs`.

## Cautions
- **Single-use processing**: Each tool can be used only once. Repeating steps voids the workflow.
- **Dependency checks**: Ensure `wall_network`, `wall_solids`, and `wall_axes` are present before resolving doors.
- **Resource limits**: Track work units and calls to avoid exceeding remaining_resources.
- **Invalid actions**: Avoid using unused tools (e.g., `calibrate_mosaic`) if not required.
- **Final submission**: Only call `publish` when `door_positions` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.