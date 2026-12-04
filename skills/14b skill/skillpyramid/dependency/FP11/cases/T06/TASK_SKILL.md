# Resolve Door Position Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver `door_positions` artifact by resolving scheduled openings in model coordinates, leveraging pre-calibrated east/west metrics and source sheets.

## Possible Strategies
1. Confirm availability of `east_metric` and `west_metric` from starting_stock
2. Assemble plan using `stitch_sheets` if `assembled_plan` is missing
3. Generate wall axes and split intersections for structural analysis
4. Derive room boundaries through wall network processing
5. Execute `resolve_door_positions` when all prerequisites are satisfied
6. Submit via `publish` once `door_positions` is confirmed

## Retrieved Lessons
- From dependency-fp11-r03: Requires `calibrate_east_sheet`, `stitch_sheets`, and room boundary generation before resolving door positions
- From dependency-fp11-r18: Room boundary generation is prerequisite for door position resolution
- From dependency-fp11-r19: `resolve_door_positions` depends on `assembled_plan` and `split_axes`

## Execution Checklist
1. [Inspect] Confirm `east_metric` and `west_metric` exist in inventory
2. [If missing] Run `stitch_sheets` using `source_sheets`, `east_metric`, and `west_metric` to produce `assembled_plan`
3. [If missing] Run `extract_wall_axes` to generate `wall_axes`
4. [If missing] Run `split_intersections` to produce `split_axes`
5. [If missing] Run `weld_endpoints` to create `wall_network`
6. [If missing] Run `trace_rooms` to derive `room_boundaries`
7. Execute `resolve_door_positions` to produce `door_positions`
8. [Verify] Confirm `door_positions` exists in inventory
9. Use `publish` to submit deliverable

## Cautions
- Avoid redundant calibration if metrics are already available in starting_stock
- Ensure no conflicting operations are repeated (e.g., re-calibrating sheets)
- Verify `resolve_door_positions` doesn't require intermediate steps not in starting_stock
- If `assembled_plan` is missing, `stitch_sheets` must be executed first
- Cannot proceed without valid wall geometry in `assembled_plan`

Current observations and environment feedback always override this skill.