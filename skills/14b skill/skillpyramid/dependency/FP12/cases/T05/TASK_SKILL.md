# Wall Model with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Model-assembly task to deliver walls_with_openings by extruding walls and cutting scheduled openings

## Possible Strategies
1. Confirm wall axes data availability from starting_stock
2. Generate full-height wall solids via extrude_walls
3. Map door positions using resolve_door_positions
4. Cut openings using cut_openings
5. Verify output completeness before publication

## Retrieved Lessons
- dependency-fp12-r18: Validated sequence of build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings for wall openings
- complete-model-assembly-workflow: Emphasized synchronized dependencies between wall and floor components
- dependency-fp12-r13: Confirmed metric calibration and plan data dependencies for successful execution

## Execution Checklist
1. Verify starting_stock contains wall_axes (already present)
2. Confirm wall_footprints availability (required for extrude_walls)
   - If missing, execute `build_wall_footprints` to establish wall geometry
3. Execute `extrude_walls` to generate full-height wall_solids
4. Run `resolve_door_positions` to map openings to model coordinates
5. Execute `cut_openings` using wall_solids and door_positions to produce walls_with_openings
6. Confirm walls_with_openings in inventory
7. Execute `publish` only when all required artifacts are confirmed

## Cautions
- Avoid reprocessing existing outputs (check inventory before executing)
- Ensure wall_solids exist before cutting openings
- Verify sufficient work_units remain (minimum 4 units required for this workflow)
- Do not execute resolve_door_positions without confirmed wall_solids
- Always validate inventory state before final publication

Current observations and environment feedback always override this skill.