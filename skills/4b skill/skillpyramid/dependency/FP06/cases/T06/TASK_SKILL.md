# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using the assembled plan and metric mosaic from the starting stock.

## Possible Strategies
1. Confirm availability of `assembled_plan` and `metric_mosaic` from starting stock.
2. Directly call `resolve_door_positions` to generate `door_positions`.
3. Publish once `door_positions` is confirmed in the inventory.

## Retrieved Lessons
- `resolve_door_positions` directly produces `door_positions` when applied to the assembled plan.
- `calibrate_mosaic` is already satisfied by the starting stock's `metric_mosaic`.
- `stitch_sheets` is unnecessary if `assembled_plan` is already available.

## Execution Checklist
1. **Check inventory**: Confirm `assembled_plan` and `metric_mosaic` are present (from starting stock).
2. **Call tool**: Execute `resolve_door_positions` to generate `door_positions`.
3. **Verify output**: Ensure `door_positions` is in the confirmed inventory.
4. **Submit**: Use `publish` to export the deliverable when all requirements are met.

## Cautions
- Avoid redundant calibrations (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) as `metric_mosaic` is already available.
- Do not repeat processing steps (e.g., `extrude_walls`, `cut_openings`) if they are not required for this task.
- Ensure `door_positions` is the only missing artifact before calling `publish`.

Current observations and environment feedback always override this skill.