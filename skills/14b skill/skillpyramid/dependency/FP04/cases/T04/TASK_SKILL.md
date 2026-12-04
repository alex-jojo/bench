# Wall Model with Openings Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to deliver `walls_with_openings` by generating solid walls from network data, resolving door positions, and cutting openings while reusing pre-calibrated metrics and assembled plans.

## Possible Strategies
1. Verify availability of wall_solids (generate via extrude_walls if missing)
2. Confirm door_positions are resolved
3. Execute cut_openings operation
4. Validate walls_with_openings in inventory

## Retrieved Lessons
- **dependency-fp04-r20** confirms the sequence `extrude_walls → resolve_door_positions → cut_openings` is required to produce `walls_with_openings` when wall_solids are not pre-existing.
- **building-complete-model-workflow** emphasizes sequential phases: calibration → network generation → openings.
- **dependency-fp04-r05** shows that if wall_solids are already present (via starting_stock or prior extrude_walls), `resolve_door_positions → cut_openings` suffices.

## Execution Checklist
1. **Inspect** to confirm starting_stock contains `assembled_plan`, `metric_mosaic`, `split_axes`, `wall_axes`, and `wall_network`.
2. If `wall_footprints` are missing:
   - Run `build_wall_footprints` to generate wall footprints (required input for extrude_walls).
3. Run `extrude_walls` to generate `wall_solids` (necessary for resolve_door_positions and cut_openings).
4. Run `resolve_door_positions` to determine door coordinates in model space.
5. Execute `cut_openings` using `wall_solids` and `door_positions` to produce `walls_with_openings`.
6. **Publish** only when `walls_with_openings` is confirmed in the inventory.

## Cautions
- Avoid reprocessing `calibrate_mosaic` or `stitch_sheets` as `metric_mosaic` and `assembled_plan` are already present.
- Ensure `extrude_walls` completes before `resolve_door_positions` and `cut_openings`.
- Monitor work_units to stay within the 12 allocated (each processing step costs 1 unit).
- Repeating any processing step (e.g., `extrude_walls`) after completion will void the candidate.

Current observations and environment feedback always override this skill.