# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and source sheets.

## Possible Strategies
1. Verify calibrated fragments (east_metric, west_metric) are available from starting stock.
2. Apply the `resolve_door_positions` tool to compute door positions in model coordinates.
3. Confirm the output meets acceptance criteria before publishing.

## Retrieved Lessons
- **dependency-fp11-r12**: Door positions require sequential calibration, axis processing, and opening resolution. `resolve_door_positions` depends on `trace_rooms`, `split_intersections`, and `weld_endpoints`.
- **dependency-fp11-r14**: Metric alignment through `stitch_sheets` and `trace_rooms` ensures coordinate consistency.
- **dependency-fp11-r03**: Coordinate resolution relies on available wall axes and network data from starting stock.

## Execution Checklist
1. **Inspect** to confirm `east_metric`, `west_metric`, and `source_sheets` are available in the inventory.
2. **Resolve door positions** using the `resolve_door_positions` tool (produces `door_positions`).
3. **Publish** the deliverable only after confirming `door_positions` is in the confirmed inventory.

## Cautions
- Ensure calibrated fragments are available before attempting door position resolution.
- Avoid omitting `resolve_door_positions` to prevent publication rejection.
- Do not repeat completed processing (e.g., reapplying `weld_endpoints`).
- Verify all required inputs (e.g., `wall_axes`, `split_axes`) are present to avoid voiding the candidate.

Current observations and environment feedback always override this skill.