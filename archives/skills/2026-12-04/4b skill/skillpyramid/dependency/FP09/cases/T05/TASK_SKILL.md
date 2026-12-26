# Cut Walls with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate walls_with_openings by sequentially processing wall axes, creating wall solids, and applying cutting operations to scheduled openings.

## Possible Strategies
1. **Use existing split_axes** (from starting stock) to split intersections.
2. **Weld endpoints** to create a coherent wall network.
3. **Extrude walls** to generate full-height wall solids.
4. **Resolve door positions** to locate openings in model coordinates.
5. **Cut openings** in wall solids to produce walls_with_openings.
6. **Publish** the final deliverable once all artifacts are confirmed.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Follow fragment calibration, axis processing, wall modeling, and opening resolution steps.
- **dependency-fp09-r14**: Ensure `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `extrude_walls` → `cut_openings` sequence.
- **dependency-fp09-r16**: Validate `assembled_plan` and calibrated metrics for fragment alignment.

## Execution Checklist
1. **Check available_outputs**: Confirm `split_axes` and `wall_axes` are present (from starting stock).
2. **Run weld_endpoints**: Join coincident endpoints to create `wall_network`.
3. **Run extrude_walls**: Generate `wall_solids` using `wall_network` and `wall_axes`.
4. **Run resolve_door_positions**: Locate scheduled openings in model coordinates to produce `door_positions`.
5. **Run cut_openings**: Apply openings to `wall_solids` to create `walls_with_openings`.
6. **Publish**: Export the final deliverable only after `walls_with_openings` is confirmed in `available_outputs`.

## Cautions
- Ensure `wall_network` is available before extruding walls.
- Verify `door_positions` are properly scheduled before cutting.
- Do not repeat completed processing steps (e.g., `weld_endpoints`).
- Use `publish` only when all required artifacts (e.g., `walls_with_openings`) are confirmed.

Current observations and environment feedback always override this skill.