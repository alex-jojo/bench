# Wall Preparation with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Prepare walls with scheduled openings by sequentially building wall structures, resolving door positions, and cutting openings using available calibrations and sheet fragments.

## Possible Strategies
1. Validate starting materials (source_sheets, west_metric)
2. Calibrate east_sheet to create east_metric (if not already present)
3. Stitch sheets to form assembled_plan
4. Construct wall network using assembled_plan
5. Build wall footprints from network
6. Extrude footprints to create wall_solids
7. Resolve door positions using calibration data
8. Cut openings in wall solids using resolved positions
9. Submit deliverable once all required outputs are confirmed

## Retrieved Lessons
- **Wall Network Dependency**: Requires wall_network construction before openings (dependency-fp05-r06, dependency-fp05-r14, dependency-fp05-r20)
- **Sequential Processing**: Must follow build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings workflow
- **Calibration Requirement**: Needs east_metric for full sheet assembly (dependency-fp05-r19)

## Execution Checklist
- **Validate Stock**: Confirm source_sheets and west_metric are available in inventory
- **Calibrate East Sheet**: If east_metric not present, execute `calibrate_east_sheet` to produce east_metric
- **Stitch Sheets**: Run `stitch_sheets` with source_sheets and west_metric to create assembled_plan
- **Construct Wall Network**: [reuse skill: construct-wall-network | when: wall_network needed | provides: wall_network]
- **Build Wall Footprints**: Execute `build_wall_footprints` using wall_network
- **Extrude Walls**: Run `extrude_walls` to generate wall_solids
- **Resolve Door Positions**: Use `resolve_door_positions` with calibration data to determine openings
- **Cut Openings**: Execute `cut_openings` with door_positions and wall_solids to produce walls_with_openings
- **Submit Deliverable**: When walls_with_openings is confirmed in inventory, use `publish` to finalize

## Cautions
- Requires west_metric calibration; may need east_metric if sheets are fragmented
- Cannot reuse completed steps (e.g., stitch_sheets or extrude_walls cannot be rerun)
- Fails if any prerequisite output (wall_network, wall_solids, door_positions) is missing
- Verify all required outputs are present before submission
- Resource constraints: 12 work units available for processing
- 14 calls remaining for completing the workflow

Current observations and environment feedback always override this skill.

## Reuse Plan
[reuse skill: construct-wall-network | when: the workflow needs construct-wall-network | provides: Builds a wall network by extracting wall axes, splitting intersections, and welding endpoints.]