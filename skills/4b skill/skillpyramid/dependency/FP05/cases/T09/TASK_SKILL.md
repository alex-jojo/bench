# Assemble Floor-Plan with Doors

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a floor-plan model with spatially coherent walls, rooms, and scheduled door openings using sequential tool application and available outputs.

## Possible Strategies
1. **Wall Preparation**: Extract wall axes, split intersections, and weld endpoints to form a coherent wall network.
2. **Door Processing**: Resolve door positions in model coordinates and cut openings in wall solids.
3. **Structural Completion**: Extrude walls to full height, build floor slabs, and stitch fragments into a unified plan.
4. **Final Validation**: Confirm all required artifacts (floor_slabs, walls_with_openings, door_positions) are present before publication.

## Retrieved Lessons
- **Sequence-based Floor-Plan Assembly**: Follow the order `extrude_walls` → `resolve_door_positions` → `cut_openings` → `trace_rooms` → `build_floor_slabs` to ensure spatial coherence.
- **Dependency-fp05-r09**: Use `east_metric` and `source_sheets` as starting points; avoid redundant calibration if `assembled_plan` is already valid.
- **Dependency-fp05-r08**: Publication requires all artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) to be confirmed in `available_outputs`.

## Execution Checklist
1. **Extract Wall Axes**: Use `extract_wall_axes` to define wall boundaries (requires `wall_axes` from starting stock).
2. **Split Intersections**: Apply `split_intersections` to refine axis connections (produces `split_axes`).
3. **Weld Endpoints**: Use `weld_endpoints` to unify wall networks (produces `wall_network`).
4. **Build Wall Footprints**: Execute `build_wall_footprints` to create base wall structures (produces `wall_footprints`).
5. **Extrude Walls**: Run `extrude_walls` to generate full-height wall solids (produces `wall_solids`).
6. **Resolve Door Positions**: Apply `resolve_door_positions` to locate openings in model coordinates (requires `wall_network` and `wall_axes`).
7. **Cut Openings**: Use `cut_openings` to finalize wall openings (requires `door_positions` and `wall_solids`).
8. **Build Floor Slabs**: Execute `build_floor_slabs` to complete floor structures (requires `wall_solids` and `source_sheets`).
9. **Stitch Sheets**: Apply `stitch_sheets` to align fragments (requires `assembled_plan` from starting stock).
10. **Publish**: Confirm all artifacts (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are in `available_outputs` before using `publish`.

## Cautions
- **Single-Use Processing**: Do not repeat completed steps (e.g., `extrude_walls` already executed). Repeating voids the candidate.
- **Work Unit Management**: Track remaining work units (start with 12) to avoid exceeding limits.
- **Door Opening Verification**: Ensure `cut_openings` is applied after `resolve_door_positions` to avoid misaligned openings.
- **Calibration**: Skip `calibrate_east_sheet`/`calibrate_west_sheet` if `assembled_plan` is already valid.
- **Artifact Confirmation**: Publication is only valid when all required outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.