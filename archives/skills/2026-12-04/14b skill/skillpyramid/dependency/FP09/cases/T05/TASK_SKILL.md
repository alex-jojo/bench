# Cut Scheduled Wall Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate `walls_with_openings` by extruding walls, resolving door positions, and cutting openings, assuming structural base preparation is already completed.

## Possible Strategies
1. Confirm `assembled_plan` and `split_axes` are available from starting_stock.
2. Generate `wall_network` by welding wall axes endpoints.
3. Build wall footprints if missing.
4. Extrude walls to create `wall_solids`.
5. Resolve door positions to map openings.
6. Cut openings in wall solids to produce `walls_with_openings`.
7. Submit deliverable via `publish`.

## Retrieved Lessons
- **process-structural-axes**: Ensures calibration of drawing fragments and processing of wall axes as a foundational step.
- **dependency-fp09-r04**: Emphasizes extruding walls before cutting openings to maintain workflow integrity.
- **dependency-fp09-r05**: Highlights the necessity of resolving door positions prior to cutting openings for accurate mapping.

## Execution Checklist
1. Verify `assembled_plan` and `split_axes` are in inventory (already present in starting_stock).
2. Use `weld_endpoints` on `wall_axes` to generate `wall_network` if missing.
3. If `wall_footprints` is not in inventory, call `build_wall_footprints`.
4. Run `extrude_walls` using `wall_footprints` to produce `wall_solids`.
5. Execute `resolve_door_positions` to generate `door_positions`.
6. Call `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
7. Confirm `walls_with_openings` is in inventory and use `publish` to submit the deliverable.

## Cautions
- Do not repeat `extrude_walls` or `cut_openings` after outputs are confirmed, as this voids the candidate.
- Ensure `door_positions` is available before calling `cut_openings`.
- Structural base preparation (via `process-structural-axes`) must be completed before proceeding.
- Verify `wall_network` is available for wall extrusion; if missing, generate it via `weld_endpoints`.

Current observations and environment feedback always override this skill.