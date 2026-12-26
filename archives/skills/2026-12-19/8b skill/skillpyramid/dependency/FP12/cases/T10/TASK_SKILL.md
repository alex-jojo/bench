# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate precise door positions in model coordinates by leveraging wall network geometry and room boundaries.

## Possible Strategies
1. Assemble plan fragments using `stitch_sheets` to create `assembled_plan`.
2. Calibrate the assembled drawing with `calibrate_mosaic` for metric alignment.
3. Extract wall axes with `extract_wall_axes` and split intersections using `split_intersections`.
4. Weld endpoints into a coherent wall network via `weld_endpoints`.
5. Trace room boundaries with `trace_rooms` to define spatial relationships.
6. Resolve door positions using `resolve_door_positions` with validated wall network and room boundaries.
7. Publish the final `door_positions` output.

## Retrieved Lessons
- **resolve-door-positions**: Directly produces `door_positions` but requires valid wall network geometry and room boundaries.
- **dependency-fp12-r07**: Confirms `resolve-door-positions` must run after wall network and room boundaries are established.
- **dependency-fp12-r09**: Emphasizes sequential processing of wall solids and door positions for structural integrity.

## Execution Checklist
- **Confirm inputs**: Ensure `wall_network` (from `weld_endpoints`/`split_intersections`) and `room_boundaries` (from `trace_rooms`) are in `available_outputs`.
- **Execute steps**: 
  1. `stitch_sheets` → `assembled_plan` (if source_sheets are available)
  2. `calibrate_mosaic` → `metric_mosaic` (for alignment)
  3. `extract_wall_axes` → `wall_axes`
  4. `split_intersections` → `split_axes`
  5. `weld_endpoints` → `wall_network`
  6. `trace_rooms` → `room_boundaries`
  7. `resolve_door_positions` → `door_positions`
- **Verify output**: Check `door_positions` appears in `available_outputs` after execution.
- **Finalize**: Use `publish` to export `door_positions` once confirmed.

## Cautions
- **Missing prerequisites**: Fails if `wall_network` or `room_boundaries` are absent before `resolve_door_positions`.
- **Single-use constraint**: Cannot repeat `resolve_door_positions` without voiding the workflow.
- **Sequential dependency**: Wall network and room boundaries must be fully processed before door position resolution.
- **Resource limits**: Monitor work units (12 available) and calls (14 remaining) to avoid exceeding limits.

Current observations and environment feedback always override this skill.