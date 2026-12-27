# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates by leveraging pre-calibrated drawing fragments and wall structures.

## Possible Strategies
1. Confirm calibrated drawing fragments (east/west sheets) are available.
2. Extract wall axes to establish spatial framework.
3. Split intersections to define wall junctions.
4. Weld endpoints to create coherent wall networks.
5. Build wall footprints and extrude walls to generate wall_solids.
6. Trace rooms to identify room boundaries.
7. Resolve door positions using room_boundaries.
8. Cut openings to integrate door placements into walls.
9. Publish the final deliverable after all artifacts are confirmed.

## Retrieved Lessons
- **construct-floor-plan-model**: Sequential integration of structural and spatial components (wall axes, wall_solids, room_boundaries).
- **sequential-integration-of-structural-and-spatial-components**: Unified wall/room processing workflow.
- **dependency-fp08-r20**: Validated sequence of steps (build_floor_slabs → extrude_walls → resolve_door_positions → cut_openings → publish).
- **dependency-fp08-r14**: Dependency chain (trace_rooms → resolve_door_positions → cut_openings) for walls_with_openings.
- **dependency-fp08-r19**: Required sequence (extrude_walls → resolve_door_positions → cut_openings) for walls_with_openings.

## Execution Checklist
1. **Confirm calibrated fragments**: Ensure `east_metric`, `west_metric`, and `metric_mosaic` are available in `available_outputs`.
2. **Extract wall axes**: Use `extract_wall_axes` to generate `wall_axes`.
3. **Split intersections**: Apply `split_intersections` to produce `split_axes`.
4. **Weld endpoints**: Execute `weld_endpoints` to create `wall_network`.
5. **Build wall footprints**: Run `build_wall_footprints` and `extrude_walls` to generate `wall_solids`.
6. **Trace rooms**: Use `trace_rooms` to obtain `room_boundaries`.
7. **Resolve door positions**: Call `resolve_door_positions` to locate openings in model coordinates.
8. **Cut openings**: Apply `cut_openings` to integrate door placements into walls, producing `walls_with_openings`.
9. **Publish**: Execute `publish` only when `door_positions` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Outputs**: Ensure `wall_solids` and `room_boundaries` are available before resolving door positions.
- **Single-Use Processing**: Do not repeat completed steps (e.g., `cut_openings` after `walls_with_openings` is already present).
- **Inventory Checks**: Verify all required artifacts (`floor_slabs`, `walls_with_openings`, `assembled_plan`) are confirmed in `available_outputs` before publishing.
- **Resource Constraints**: Track work units and remaining calls to avoid exceeding limits.
- **Order Dependency**: Steps must be completed in sequence; skipping or reordering voids the candidate.

Current observations and environment feedback always override this skill.