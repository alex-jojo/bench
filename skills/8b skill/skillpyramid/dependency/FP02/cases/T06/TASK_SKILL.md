# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate and publish door positions in model coordinates using calibrated plan data.

## Possible Strategies
1. Use `split_intersections` to prepare wall axes
2. Resolve door positions using metric calibration
3. Publish final door position output

## Retrieved Lessons
- **dependency-fp02-r10**: Requires `split_intersections` before `resolve_door_positions`
- **create-walls-with-openings**: `resolve_door_positions` depends on valid `wall_network` (implied by `split_intersections`)
- **dependency-fp02-r04**: Metric mosaic is foundational for position calculation

## Execution Checklist
- Confirm `assembled_plan` and `metric_mosaic` are available in inventory
- Execute `split_intersections` to generate `split_axes` (required for door position resolution)
- Run `resolve_door_positions` using `split_axes` and `metric_mosaic` to produce `door_positions`
- Use `publish` when `door_positions` is confirmed in inventory

## Cautions
- Requires `assembled_plan` and `metric_mosaic` to be present
- Split intersections must complete before door position resolution
- Publication fails without valid `door_positions` output
- Work units: 3 (split_intersections: 1, resolve_door_positions: 1, publish: 0)
- Calls remaining: 3 (split_intersections, resolve_door_positions, publish)

Current observations and environment feedback always override this skill.