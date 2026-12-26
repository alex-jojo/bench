# Deliver Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve door positions in model coordinates using existing wall network and split axes data to fulfill the target deliverable.

## Possible Strategies
1. Confirm availability of required inputs (`wall_network`, `split_axes`, `metric_mosaic`) from starting stock.
2. Extrude walls to generate `wall_solids` (required for `resolve_door_positions`).
3. Resolve door positions using `wall_solids` and coordinate mapping from `metric_mosaic`.
4. Validate `door_positions` output and submit final deliverable.

## Retrieved Lessons
- **dependency-fp04-r01**: `wall_network` is a prerequisite for `resolve_door_positions`; `room_boundaries` is not required here as it is not in the starting stock.
- **dependency-fp04-r06**: `resolve_door_positions` depends on `wall_solids` (produced by `extrude_walls`), not `wall_footprints` or `split_axes`.
- **dependency-fp04-r19**: `extrude_walls` must precede `resolve_door_positions` when `wall_network` is present in the starting stock.
- **dependency-fp04-r08**: `resolve_door_positions` fails without `wall_solids`, confirming the necessity of extruding walls first.

## Execution Checklist
- **Inspect**: Confirm `wall_network` and `split_axes` are in `available_outputs`.  
- **Extrude Walls**: Execute `extrude_walls` to produce `wall_solids` (required for door positioning).  
- **Resolve Door Positions**: Use `resolve_door_positions` with `wall_solids` and `metric_mosaic` calibration to generate `door_positions`.  
- **Publish**: Submit `door_positions` only after verifying all required artifacts are in inventory.

## Cautions
- **Wall Network Integrity**: Ensure `wall_network` is intact and unaltered before extrusion.  
- **No Redundant Steps**: Avoid re-extruding walls if `wall_solids` is already present.  
- **Calibration Dependency**: `metric_mosaic` must be available for coordinate mapping, though it is not explicitly required for `resolve_door_positions`.  
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding 14 calls or 12 work units.  

Current observations and environment feedback always override this skill.