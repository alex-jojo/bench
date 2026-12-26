# Wall Openings with West Metric Calibration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls with all scheduled openings cut using the provided west metric calibration and starting stock.

## Possible Strategies
1. Confirm west_metric availability from starting stock
2. Build wall footprints from source_sheets
3. Extrude walls to create wall_solids
4. Resolve door positions using metric alignment
5. Cut openings in wall_solids to produce walls_with_openings

## Retrieved Lessons
- **dependency-fp09-r04**: Wall network calibration must precede extrusion and openings
- **dependency-fp09-r05**: Reuse wall network construction for openings workflow
- **dependency-fp09-r08**: Sequential processing requires extrusion before openings
- **dependency-fp09-r09**: Publish requires all outputs including walls_with_openings

## Execution Checklist
- [ ] Confirm west_metric is available in starting stock
- [ ] Execute `build_wall_footprints` to create wall_footprints from source_sheets
- [ ] Run `extrude_walls` to generate wall_solids from wall_footprints
- [ ] Call `resolve_door_positions` to determine opening locations
- [ ] Apply `cut_openings` with wall_solids and door_positions to produce walls_with_openings
- [ ] Use `publish` when walls_with_openings is confirmed in inventory

## Cautions
- Requires west_metric from starting stock; missing wall_footprints may need additional calibration
- Ensure all prerequisites (wall_solids, door_positions) are present before cut_openings
- Monitor remaining calls and work units; submission requires valid inventory
- Avoid repeating completed operations or using missing inputs
- Verify all outputs are present before final publication

Current observations and environment feedback always override this skill.