# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using existing calibrated fragments and wall network infrastructure.

## Possible Strategies
1. Extract wall axes from existing calibrated fragments (east_metric, west_metric).
2. Split wall axes at intersections to create split_axes.
3. Weld coincident endpoints into a coherent wall network.
4. Build wall footprints and extrude walls to full height.
5. Resolve door positions using the aligned wall network and model coordinates.
6. Confirm door_positions is in confirmed inventory before publishing.

## Retrieved Lessons
- **dependency-fp05-r01**: Door positions require pre-established wall axes and a connected wall network.
- **sequence-based-floor-plan-assembly**: Wall preparation (axes, splits, welding) must precede door resolution.
- **dependency-fp05-r06**: Door resolution depends on fully prepared wall network and resolved door positions.

## Execution Checklist
1. **Extract wall axes** (`extract_wall_axes`) to establish baseline coordinates.
2. **Split intersections** (`split_intersections`) to refine axis connections.
3. **Weld endpoints** (`weld_endpoints`) to create a unified wall network.
4. **Build wall footprints** (`build_wall_footprints`) and **extrude walls** (`extrude_walls`) to form solid walls.
5. **Resolve door positions** (`resolve_door_positions`) using the aligned wall network.
6. **Confirm** `door_positions` is in `available_outputs`.
7. **Publish** when all artifacts are confirmed.

## Cautions
- Ensure calibration outputs (east_metric, west_metric) are available before axis extraction.
- Do not repeat completed steps (e.g., re-extrude walls after extrude_walls has run).
- If `door_positions` is missing, the publication will fail; recheck wall network alignment.
- Avoid using unused tools like `calibrate_east_sheet` if calibrated fragments are already in starting stock.

Current observations and environment feedback always override this skill.