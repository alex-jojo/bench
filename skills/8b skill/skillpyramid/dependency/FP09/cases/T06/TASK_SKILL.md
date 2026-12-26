# Door Position Resolution Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates for architectural floor plans using calibrated fragments and wall network data.

## Possible Strategies
1. Stitch east/west fragments into assembled plan
2. Calibrate assembled plan to metric system
3. Extract and split wall axes
4. Weld wall endpoints into network
5. Resolve door positions using wall network

## Retrieved Lessons
- **dependency-fp09-r15**: `resolve_door_positions` is required before `publish` and produces the target output
- **dependency-fp09-r07**: Wall network construction is prerequisite for door position resolution
- **dependency-fp09-r16**: Sequential processing requires assembled plan and metric calibration

## Execution Checklist
- [ ] Confirm `east_metric` and `west_metric` are available (starting stock)
- [ ] Execute `stitch_sheets` to create `assembled_plan`
- [ ] Calibrate assembled plan with `calibrate_mosaic` (or individual sheets if needed)
- [ ] Extract wall axes with `extract_wall_axes`
- [ ] Split axes at intersections with `split_intersections`
- [ ] Weld endpoints into network with `weld_endpoints`
- [ ] Verify `wall_network` is available
- [ ] Execute `resolve_door_positions` to generate `door_positions`
- [ ] Confirm `door_positions` is in inventory
- [ ] Use `publish` to export deliverable

## Cautions
- Requires complete wall network calibration
- Missing inputs void processing (e.g., uncalibrated sheets)
- Limited work units (12 available) necessitate optimal ordering
- Cannot repeat completed operations
- Must precede publication
Current observations and environment feedback always override this skill.