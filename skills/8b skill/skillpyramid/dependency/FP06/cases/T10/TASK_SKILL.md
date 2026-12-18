# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by sequentially processing source sheets, calibrating fragments, and resolving door placements in model coordinates.

## Possible Strategies
1. Stitch source sheets into an assembled plan for unified metric alignment.
2. Calibrate east and west fragments to establish consistent measurements.
3. Extract and split wall axes to define structural relationships.
4. Extrude walls into solids to create a 3D framework.
5. Resolve door positions using the calibrated wall network.

## Retrieved Lessons
- **Explicit Tool Invocation**: `resolve_door_positions` must be called directly to produce `door_positions` (dependency-fp06-r06).
- **Sequential Dependencies**: Calibration, axis extraction, and wall extrusion are prerequisites for accurate door placement (dependency-fp06-r01).
- **Metric Alignment**: Calibrating fragments ensures consistent coordinates across the plan (calibrate_east_sheet, calibrate_west_sheet).

## Execution Checklist
1. **Stitch Sheets**: Use `stitch_sheets` to combine source_sheets into an assembled_plan.  
2. **Calibrate Fragments**: Run `calibrate_east_sheet` and `calibrate_west_sheet` to produce east_metric and west_metric.  
3. **Calibrate Mosaic**: Use `calibrate_mosaic` with east_metric and west_metric to align the assembled_plan.  
4. **Extract Axes**: Call `extract_wall_axes` on the calibrated plan to get wall_axes.  
5. **Split Intersections**: Use `split_intersections` to create split_axes for junction handling.  
6. **Weld Endpoints**: Run `weld_endpoints` to form a cohesive wall_network.  
7. **Extrude Walls**: Generate wall_solids from the wall_network via `extrude_walls`.  
8. **Resolve Positions**: Execute `resolve_door_positions` on the wall_solids to produce door_positions.  
9. **Publish**: Use `publish` to deliver door_positions once confirmed in inventory.

## Cautions
- **Missing Prerequisites**: Skipping calibration or axis extraction invalidates wall_network, causing `resolve_door_positions` to fail.  
- **Single Use**: `resolve_door_positions` must be called exactly once; retries waste calls.  
- **Inventory Check**: Verify `door_positions` is in available_outputs before publishing.  
- **Resource Limits**: Monitor work_units (max 12) and remaining_calls (max 14) to avoid premature exhaustion.  

Current observations and environment feedback always override this skill.