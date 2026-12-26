# Door Position Model Calibration

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Calibrate door positions in model coordinates using available drawing fragments, wall axes, and structural outputs.

## Possible Strategies
1. **Stitch Fragments**: Align east and west fragments using `stitch_sheets` to create an assembled plan.
2. **Extract Axes**: Use `extract_wall_axes` to define wall networks.
3. **Split Intersections**: Apply `split_intersections` to resolve wall crossings.
4. **Weld Endpoints**: Join coincident endpoints with `weld_endpoints` to form a coherent wall network.
5. **Resolve Positions**: Use `resolve_door_positions` to locate openings in model coordinates.
6. **Publish**: Confirm all outputs in the inventory and execute `publish`.

## Retrieved Lessons
- **Architectural Model Workflow**: Sequential calibration of fragments, axis processing, and wall modeling are critical for accurate door positioning.
- **Dependency R12**: `extract_wall_axes`, `split_intersections`, `weld_endpoints`, and `resolve_door_positions` must be executed in order to generate `door_positions`.
- **Dependency R14**: Wall network formation (`split_intersections` → `weld_endpoints`) is required before resolving door positions.

## Execution Checklist
- **Stitch Sheets**: Use `stitch_sheets` to register east and west fragments (already calibrated via `east_metric` and `west_metric`).
- **Extract Wall Axes**: Run `extract_wall_axes` to define wall boundaries.
- **Split Intersections**: Execute `split_intersections` to resolve wall crossings.
- **Weld Endpoints**: Apply `weld_endpoints` to form a coherent wall network.
- **Resolve Door Positions**: Call `resolve_door_positions` to locate openings in model coordinates.
- **Publish**: Confirm `door_positions` in `available_outputs` and execute `publish`.

## Cautions
- Ensure `wall_axes` and `split_axes` are available before `weld_endpoints` or `resolve_door_positions`.
- Avoid recalibrating already calibrated fragments (e.g., `calibrate_east_sheet` or `calibrate_west_sheet`).
- Missing intermediate outputs (e.g., `wall_solids`) invalidate the final deliverable.
- Use `publish` only after all required artifacts (e.g., `door_positions`) are confirmed in the inventory.