# Deliver Walls with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls with all scheduled openings cut by resolving door positions and executing precise wall modifications.

## Possible Strategies
1. Resolve door positions using available axis data
2. Extrude walls to create full-height solids
3. Cut openings in walls using resolved door positions
4. Validate inventory completeness before submission

## Retrieved Lessons
- **floor-plan-construction-workflow**: Modular operation sequencing ensures structural integrity
- **dependency-fp10-r17**: Cut openings must follow door position resolution
- **dependency-fp10-r18**: Wall footprints and extrusion are prerequisites for openings
- **dependency-fp10-r19**: Wall construction must precede door opening operations

## Execution Checklist
- [ ] Confirm inventory contains: `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, `wall_network`
- [ ] Execute `resolve_door_positions` to generate `door_positions` using `split_axes` and `wall_axes`
- [ ] Run `build_wall_footprints` to create `wall_footprints` from `wall_network`
- [ ] Apply `extrude_walls` to produce `wall_solids` from `wall_footprints`
- [ ] Verify `wall_solids` and `door_positions` are present
- [ ] Execute `cut_openings` to generate `walls_with_openings`
- [ ] Confirm `walls_with_openings` is in inventory
- [ ] Use `publish` to submit deliverable

## Cautions
- Missing `wall_solids` or `door_positions` will fail `cut_openings`
- Ensure all prerequisites are completed before proceeding
- Work units are limited (12 available), optimize step order
- Submission requires complete inventory of required outputs

Current observations and environment feedback always override this skill.