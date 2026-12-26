# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates by integrating wall data and room boundaries from the starting stock.

## Possible Strategies
1. Calibrate east and west fragments to align sheets.
2. Stitch calibrated fragments into an assembled plan.
3. Extrude wall footprints into full-height solids.
4. Trace rooms to establish boundaries.
5. Resolve door positions using wall solids and calibrated data.
6. Publish once door positions are confirmed.

## Retrieved Lessons
- **dependency-fp03-r15**: Requires wall_network and calibrated sheets for accurate door positioning.
- **dependency-fp03-r06**: Validates that `resolve_door_positions` depends on `room_boundaries` from `trace_rooms`.
- **dependency-fp03-r18**: Demonstrates the necessity of wall extrusion before door position resolution.

## Execution Checklist
- **Inspect** available_outputs to confirm `source_sheets` and starting stock.
- **Calibrate east and west sheets** (`calibrate_east_sheet`, `calibrate_west_sheet`) to produce `east_metric`, `west_metric`.
- **Stitch sheets** (`stitch_sheets`) to create `assembled_plan`.
- **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) to generate `wall_solids`.
- **Split intersections** (`split_intersections`) and **weld endpoints** (`weld_endpoints`) to form `wall_network`.
- **Trace rooms** (`trace_rooms`) to obtain `room_boundaries`.
- **Resolve door positions** (`resolve_door_positions`) using `wall_solids` and `assembled_plan` to produce `door_positions`.
- **Publish** (`publish`) once `door_positions` is confirmed in `available_outputs`.

## Cautions
- Requires complete `wall_network` and `room_boundaries` for accurate positioning.
- Avoid repeating steps like `trace_rooms` or `calibrate_east_sheet` after execution.
- Ensure `assembled_plan` is calibrated before resolving door positions.
- Submission fails if `door_positions` is missing from `available_outputs`.