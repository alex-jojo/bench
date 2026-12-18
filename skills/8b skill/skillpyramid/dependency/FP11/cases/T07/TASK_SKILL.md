# Wall Openings Delivery Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with scheduled openings by resolving dependencies between structural elements, room boundaries, and door placements.

## Possible Strategies
1. Calibrate both fragments (east and west) to align the plan
2. Assemble the plan from source sheets using calibrated fragments
3. Extract and process wall axes to form a network
4. Extrude walls into full-height solids
5. Resolve door positions using wall network data
6. Cut openings in wall solids to create final output

## Retrieved Lessons
- **Mandatory Wall Construction**: Walls must be fully constructed (extruded) before openings can be cut (dependency-fp11-r19)
- **Sequential Processing**: Door positions must be resolved before openings are cut (dependency-fp11-r11)
- **Fragment Calibration**: Both east and west fragments need calibration for plan assembly (sequential-model-assembly)

## Execution Checklist
- **Calibrate East Fragment**: Run `calibrate_east_sheet` to produce `east_metric` (required for stitching)
- **Assemble Plan**: Use `stitch_sheets` with `east_metric` and existing `west_metric` to create `assembled_plan`
- **Extract Wall Axes**: Execute `extract_wall_axes` on `assembled_plan` to get `wall_axes`
- **Split Intersections**: Run `split_intersections` on `wall_axes` to produce `split_axes`
- **Weld Endpoints**: Use `weld_endpoints` on `split_axes` to form `wall_network`
- **Trace Rooms**: Execute `trace_rooms` on `wall_network` to get `room_boundaries`
- **Extrude Walls**: Run `extrude_walls` to create `wall_solids` from `wall_network`
- **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` to produce `door_positions`
- **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to deliver `walls_with_openings`
- **Publish**: Use `publish` when `walls_with_openings` is confirmed in inventory

## Cautions
- Requires both east and west fragments to be calibrated for plan assembly
- Work units are limited (12 available), prioritize critical steps
- Missing `east_metric` will block plan assembly
- Cannot repeat completed processing steps
- Final publication requires all structural elements to be explicitly generated

Current observations and environment feedback always override this skill.