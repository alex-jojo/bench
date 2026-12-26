# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls into solids and cutting scheduled openings, requiring a validated wall network and calibrated drawing fragments.

## Possible Strategies
1. Calibrate east fragment to complete metric calibration
2. Stitch fragments into a common frame
3. Extract and process wall axes into a network
4. Extrude walls into solids
5. Resolve door positions
6. Cut openings in wall solids

## Retrieved Lessons
- **dependency-fp05-r04**: Deliver walls with openings requires `extrude_walls` and `cut_openings` after wall network construction
- **dependency-fp05-r20**: Wall Model Construction with Openings (delegates to wall-network-construction)

## Execution Checklist
1. Calibrate east fragment using `calibrate_east_sheet` if east_metric is missing
2. Stitch fragments using `stitch_sheets` to produce assembled_plan
3. Extract wall axes using `extract_wall_axes`
4. Split axes at intersections using `split_intersections`
5. Weld endpoints into network using `weld_endpoints`
6. Extrude walls into solids using `extrude_walls`
7. Resolve door positions using `resolve_door_positions`
8. Cut openings in wall solids using `cut_openings`
9. Confirm `walls_with_openings` in available_outputs
10. Use `publish` to submit deliverable

## Cautions
- Must avoid repeating completed operations (check inventory first)
- Requires exact input calibration sequence (east_metric must be generated if missing)
- Depends on unstated wall footprint generation (ensure wall_network is valid)
- Cannot proceed to `cut_openings` without both `wall_solids` and `door_positions`
- Output is irreversibly consumed by downstream operations like `publish`

Current observations and environment feedback always override this skill.