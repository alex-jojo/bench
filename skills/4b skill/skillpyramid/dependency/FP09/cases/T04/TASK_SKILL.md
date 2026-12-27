# Cut Wall Openings Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform structural modification to cut scheduled openings in walls using calibrated fragments and existing wall network data.

## Possible Strategies
1. Use the existing wall network (`wall_network`) to extrude walls into full-height solids.
2. Resolve door positions using wall axes and split intersections.
3. Cut openings in the generated wall solids using calibrated fragments.

## Retrieved Lessons
- **sequential-floor-plan-modeling-workflow**: Calibration → assembly → modification sequence.
- **dependency-fp09-r14**: Axis splitting and network integration are critical for door positioning.
- **dependency-fp09-r17**: Opening coordination requires metric calibration and validated wall solids.

## Execution Checklist
1. **Extrude Walls**: Run `extrude_walls` with `wall_network` (from starting_stock) to generate `wall_solids`.
2. **Resolve Door Positions**: Use `resolve_door_positions` with `wall_network` and `split_axes` (from starting_stock) to get `door_positions`.
3. **Cut Openings**: Execute `cut_openings` with `wall_solids` and `door_positions` to produce `walls_with_openings`.
4. **Publish**: Confirm `walls_with_openings` is in `available_outputs` and call `publish`.

## Cautions
- Ensure `wall_solids` are generated before cutting openings.
- Verify calibration fragments (`east_metric`, `west_metric`) align with `assembled_plan`.
- Avoid reusing completed tools (e.g., `split_intersections`) if already in starting_stock.
- If `cut_openings` fails, check for missing inputs (e.g., `wall_solids` or `door_positions`).

Current observations and environment feedback always override this skill.