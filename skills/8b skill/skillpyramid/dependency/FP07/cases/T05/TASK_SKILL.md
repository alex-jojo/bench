# Wall Openings Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver walls_with_openings by sequentially extruding walls, resolving door positions, and cutting openings using available plan fragments and calibration data.

## Possible Strategies
1. Confirm required inputs (wall_solids, door_positions) are available
2. Extrude walls from footprints to create wall_solids
3. Resolve door positions using wall network and axes
4. Cut openings in wall solids using resolved door positions

## Retrieved Lessons
- **Extrude Walls First**: `extrude_walls` must precede `cut_openings` to ensure wall solids exist before openings are cut (dependency-fp07-r09).
- **Wall Network Requirements**: `resolve_door_positions` requires `wall_network` and `room_boundaries`, which depend on `split_intersections`, `weld_endpoints`, and `trace_rooms` (dependency-fp07-r03).
- **Sequential Dependency**: `walls_with_openings` requires `cut_openings`, which depends on `door_positions` and `wall_solids` (dependency-fp07-r06).

## Execution Checklist
- **Check Inventory**: Confirm `wall_solids` and `door_positions` are available. If missing:
  - **Extrude Walls**: Use `extrude_walls` to generate `wall_solids` from existing footprints.
  - **Build Wall Network**:
    - Ensure `split_axes` (already in stock) and `wall_axes` (from starting stock) are present.
    - Use `weld_endpoints` to create `wall_network`.
  - **Trace Rooms**: Use `trace_rooms` to generate `room_boundaries`.
  - **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` and `room_boundaries` to produce `door_positions`.
- **Cut Openings**: Use `cut_openings` with `wall_solids` and `door_positions` to generate `walls_with_openings`.
- **Submit**: Use `publish` to deliver `walls_with_openings` once all requirements are met.

## Cautions
- **Resource Limits**: Ensure sufficient work units (12 available) for sequential operations. Extruding walls and resolving door positions are resource-intensive.
- **Inventory Checks**: Verify `split_axes` and `wall_axes` are present before welding endpoints. Missing inputs will void the workflow.
- **Order Sensitivity**: Reordering steps like `trace_rooms` before `build_wall_footprints` may fail due to missing dependencies. Stick to the validated sequence.
- **Submission Condition**: Only use `publish` when `walls_with_openings` is confirmed in the inventory and work units remain sufficient for final submission.