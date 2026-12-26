# Resolve Door Positions from Assembled Plan

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve `door_positions` using an assembled plan and metric mosaic, ensuring geometric consistency through wall network integration and extrusion workflow dependencies.

## Possible Strategies
1. Verify `assembled_plan` and `metric_mosaic` are available for coordinate alignment.
2. Execute `resolve_door_positions` with wall network data derived from `assembled_plan`.
3. Confirm `door_positions` output meets requirements before submission.

## Retrieved Lessons
- **dependency-fp10-r07**: Requires explicit `resolve_door_positions` invocation after wall extrusion/cutting workflow.
- **extrude-walls-before-cut-openings**: Ensures wall solids are generated before cutting openings, with door position resolution as a prerequisite.
- **dependency-fp10-r01**: Integrates wall network data for geometric consistency.

## Execution Checklist
- **Check Inventory**: Ensure `assembled_plan` and `metric_mosaic` are in `available_outputs`.
- **Execute Tool**: Call `resolve_door_positions` with `assembled_plan` and `metric_mosaic` as inputs.
- **Validate Output**: Confirm `door_positions` appears in `available_outputs` before submission.

## Cautions
- Assumes `assembled_plan` is properly calibrated with `metric_mosaic`.
- Requires `wall_network` for accurate coordinate alignment; verify its presence.
- If `door_positions` appears inconsistent, recheck wall extrusion/cutting workflow prerequisites.