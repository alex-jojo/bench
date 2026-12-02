# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` output by resolving scheduled door openings using validated wall geometry, ensuring alignment with architectural plan fragments.

## Possible Strategies
1. Stitch fragmented source_sheets into an assembled plan
2. Calibrate assembled drawing for metric alignment
3. Extract and split wall axes for network analysis
4. Extrude wall footprints into 3D solids
5. Resolve door positions from wall openings

## Retrieved Lessons
- **resolve-door-positions**: Direct output producer requiring wall geometry input
- **dependency-fp12-r14**: Wall solids/network are prerequisite inputs
- **dependency-fp12-r07**: Must precede publication with valid door positions
- **dependency-fp12-r01**: Full geometry resolution workflow for complex plans

## Execution Checklist
- [ ] Confirm `source_sheets` in inventory (starting stock)
- [ ] Execute `stitch_sheets` → produce `assembled_plan`
- [ ] Run `calibrate_mosaic` → produce `metric_mosaic`
- [ ] Extract wall axes: `extract_wall_axes` → `wall_axes`
- [ ] Split axes at intersections: `split_intersections` → `split_axes`
- [ ] Extrude wall footprints: `extrude_walls` → `wall_solids`
- [ ] Weld endpoints into network: `weld_endpoints` → `wall_network`
- [ ] Verify `wall_network` or `wall_solids` in inventory
- [ ] Execute `resolve_door_positions` with wall geometry input
- [ ] Confirm `door_positions` appears in `available_outputs`
- [ ] Use `publish` when all required outputs are confirmed

## Cautions
- Requires complete wall geometry (network or solids) as input
- Missing inputs will void the candidate and end the order
- Cannot operate on 2D footprints or unconnected axes
- Must precede `publish` in workflows requiring physical door data
- Verify `door_positions` is present before final submission

Current observations and environment feedback always override this skill.