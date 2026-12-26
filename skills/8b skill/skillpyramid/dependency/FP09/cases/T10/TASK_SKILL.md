# Door Position Resolution in Architectural Drawings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates from architectural drawings using calibrated fragments and wall network data.

## Possible Strategies
1. Calibrate east and west fragments to create metric references
2. Stitch fragments into an assembled plan
3. Extract wall axes and split intersections
4. Weld endpoints to form a coherent wall network
5. Extrude walls to create solid geometry
6. Resolve door positions using the wall network

## Retrieved Lessons
- **Wall Network Prerequisites**: Door position resolution requires a fully constructed wall network (dependency-fp09-r07)
- **Publication Dependency**: Door positions must be resolved before final publication (dependency-fp09-r15)
- **Sequential Construction**: Wall solids must be created before cutting openings (dependency-fp09-r18)

## Execution Checklist
- [ ] Confirm `source_sheets` are available in starting stock
- [ ] Execute `calibrate_east_sheet` to produce `east_metric`
- [ ] Execute `calibrate_west_sheet` to produce `west_metric`
- [ ] Run `stitch_sheets` to create `assembled_plan`
- [ ] Use `extract_wall_axes` to generate `wall_axes`
- [ ] Apply `split_intersections` to produce `split_axes`
- [ ] Execute `weld_endpoints` to create `wall_network`
- [ ] Run `extrude_walls` to generate `wall_solids`
- [ ] Call `resolve_door_positions` to produce `door_positions`
- [ ] Verify `door_positions` is available in inventory
- [ ] Use `publish` to export deliverable when all requirements are met

## Cautions
- Requires complete wall network construction before resolving door positions
- Calibrate fragments before assembling plan
- Cannot proceed without `resolve_door_positions` tool
- Ensure all prerequisite outputs are available before executing each step
- Monitor work units and remaining calls carefully

Current observations and environment feedback always override this skill.