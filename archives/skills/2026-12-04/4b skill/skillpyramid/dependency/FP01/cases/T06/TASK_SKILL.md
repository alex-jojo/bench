# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door positions in model coordinates using calibrated drawing fragments and spatial relationships.

## Possible Strategies
1. **Calibrate Fragments**: Use existing `east_metric` and `west_metric` (from starting stock) to ensure metric consistency.
2. **Assemble Plan**: Stitch east and west fragments into an assembled plan using `stitch_sheets` if `assembled_plan` is not already available.
3. **Extract Wall Axes**: Use `extract_wall_axes` to define wall axes across the plan.
4. **Split Intersections**: Use `split_intersections` to handle crossings and junctions.
5. **Generate Wall Network**: Use `weld_endpoints` to join coincident endpoints into a coherent wall network.
6. **Resolve Door Positions**: Call `resolve_door_positions` to map scheduled openings to model coordinates.
7. **Publish**: Confirm `door_positions` is in the inventory and use `publish` to finalize the deliverable.

## Retrieved Lessons
- **Wall Network and Assembled Plan**: `resolve_door_positions` requires `wall_network` and `assembled_plan` (dependency-fp01-r01).
- **Sequential Workflow**: Follow the complete-model-construction workflow to ensure dependencies are met (complete-model-construction).
- **Avoid Missing Outputs**: Ensure `walls_with_openings` is generated if required by later steps (dependency-fp01-r04).

## Execution Checklist
1. **Check Inventory**: Confirm `assembled_plan` is available. If not, call `stitch_sheets`.
2. **Extract Wall Axes**: Use `extract_wall_axes` to generate `wall_axes`.
3. **Split Intersections**: Use `split_intersections` to generate `split_axes`.
4. **Weld Endpoints**: Use `weld_endpoints` to generate `wall_network`.
5. **Resolve Door Positions**: Call `resolve_door_positions` to generate `door_positions`.
6. **Publish**: Use `publish` only when `door_positions` is confirmed in the inventory.

## Cautions
- **Missing Intermediate Outputs**: If `wall_network` or `assembled_plan` is missing, the `resolve_door_positions` step will fail.
- **Resource Constraints**: Use work units efficiently, as each processing step consumes one unit.
- **Order Dependency**: Ensure all prior steps (calibration, stitching, wall extraction) are completed before resolving door positions.
- **Publication Rule**: `publish` is only valid when all required outputs (`door_positions`) are confirmed in the inventory.

Current observations and environment feedback always override this skill.