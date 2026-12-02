# Resolve Door Positions from Fragmented Plans

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `door_positions` by integrating wall data from fragmented metric sheets (`east_metric`, `west_metric`) and spatial relationships derived from wall networks and room boundaries.

## Possible Strategies
1. Build wall footprints and extrude walls to create wall solids
2. Split and weld axes to form a continuous wall network
3. Trace rooms to establish spatial boundaries
4. Resolve door positions using calibrated metric sheets and wall solids
5. Finalize with publication when all artifacts are confirmed

## Retrieved Lessons
- **Wall Network Formation**: Requires `split_intersections` and `weld_endpoints` to create continuous walls (from dependency-fp03-r19)
- **Room Boundary Integration**: Must trace rooms after wall network formation (from dependency-fp03-r15)
- **Calibration Dependency**: Uses existing `east_metric` and `west_metric` instead of full mosaic calibration (from dependency-fp03-r18)
- **Single-Use Constraints**: Cannot repeat wall processing steps once executed (from dependency-fp03-r04)

## Execution Checklist
1. **Validate Starting Stock**:
   - Confirm `east_metric`, `west_metric`, and `source_sheets` are in `available_outputs`
   - Check `wall_network` is not already present (if it is, skip to step 3)

2. **Build Wall Infrastructure**:
   - Execute `build_wall_footprints` to generate `wall_footprints`
   - Run `extrude_walls` to create `wall_solids`
   - Apply `split_intersections` to produce `split_axes`
   - Use `weld_endpoints` to form `wall_network`

3. **Establish Spatial Boundaries**:
   - Run `trace_rooms` with `wall_network` to obtain `room_boundaries`
   - Verify `room_boundaries` appears in `available_outputs`

4. **Resolve Door Positions**:
   - Execute `resolve_door_positions` using `wall_solids` and `assembled_plan` (derived from `source_sheets`)
   - Confirm `door_positions` is listed in `available_outputs`

5. **Finalize Output**:
   - Use `publish` to export `door_positions` when all requirements are met

## Cautions
- **Missing Intermediate Outputs**: If any step fails (e.g., missing `wall_network`), the entire process must restart
- **Calibration Assumption**: Relies on pre-existing `east_metric`/`west_metric` rather than full mosaic calibration
- **Single-Use Constraints**: Cannot reapply wall processing steps after execution
- **Order Sensitivity**: Must trace rooms before resolving door positions to ensure spatial alignment

Current observations and environment feedback always override this skill.