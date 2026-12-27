# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and existing wall axes.

## Possible Strategies
1. Use the `resolve_door_positions` tool with available east_metric and west_metric from starting stock.
2. Verify that wall axes (split_axes, wall_axes) are already processed from prior calibration steps.
3. Confirm that door openings are mapped to model coordinates without requiring additional calibration.

## Retrieved Lessons
- `resolve_door_positions` directly produces the required output `door_positions`.
- `calibrate_east_sheet` and `calibrate_west_sheet` are pre-requisite steps already completed via starting stock.
- `split_intersections` and `weld_endpoints` ensure wall network coherence for accurate door placement.

## Execution Checklist
1. Confirm `east_metric` and `west_metric` are in available_outputs (already satisfied by starting stock).
2. Call `resolve_door_positions` to locate door openings in model coordinates.
3. Verify `door_positions` is added to confirmed inventory.
4. Use `publish` only when all required artifacts (door_positions, walls_with_openings) are confirmed.

## Cautions
- Requires `east_metric` and `west_metric` inputs; these are already available.
- No repeated processing of completed steps (e.g., `calibrate_east_sheet`).
- Missing `door_positions` voids the candidate; ensure `resolve_door_positions` is called.
- Final `publish` is valid only when all artifacts meet acceptance criteria.

Current observations and environment feedback always override this skill.