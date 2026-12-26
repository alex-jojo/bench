# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` output by establishing a metrically aligned wall network and resolving scheduled openings in model coordinates.

## Possible Strategies
1. Construct wall footprints and extrude walls to form structural base
2. Split axes at intersections and weld endpoints to create wall network
3. Calibrate fragments for metric alignment
4. Resolve door positions using network and axes data
5. Publish final output when all prerequisites are met

## Retrieved Lessons
- **dependency-fp10-r07**: `resolve_door_positions` must be executed before `publish` to produce required output
- **dependency-fp10-r01**: Requires prior completion of `split_intersections` and `weld_endpoints` for valid wall network
- **floor-plan-construction-workflow**: Modular sequencing of wall network formation and door resolution

## Execution Checklist
- [ ] Confirm `source_sheets` available in starting_stock
- [ ] Execute `build_wall_footprints` to generate `wall_footprints`
- [ ] Run `extrude_walls` to produce `wall_solids`
- [ ] Apply `split_intersections` for axis splitting → `split_axes`
- [ ] Use `weld_endpoints` to form wall network → `wall_network`
- [ ] Verify `wall_network` and `split_axes` in inventory
- [ ] Execute `resolve_door_positions` to generate `door_positions`
- [ ] Confirm `door_positions` in inventory before publishing
- [ ] Use `publish` to deliver final output

## Cautions
- Assumes `source_sheets` are properly calibrated (may require `stitch_sheets`/`calibrate_mosaic` if misaligned)
- Requires sequential processing of dependencies; parallel operations may void candidate
- Limited work_units (12 available) may restrict simultaneous operations
- If `door_positions` already exists in inventory, skip preprocessing steps
- Publication fails if `door_positions` is absent from inventory

Current observations and environment feedback always override this skill.