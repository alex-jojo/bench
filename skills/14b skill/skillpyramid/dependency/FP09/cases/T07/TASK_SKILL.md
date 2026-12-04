# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate wall solids with scheduled openings (`walls_with_openings`) by assembling the drawing, processing wall axes, and cutting openings in sequence.

## Possible Strategies
1. Assemble drawing fragments using `stitch_sheets` to create a unified plan
2. Extract and process wall axes through `extract_wall_axes` and `split_intersections`
3. Build wall footprints and extrude walls to create `wall_solids`
4. Resolve door positions using `resolve_door_positions`
5. Cut openings in wall solids using `cut_openings`

## Retrieved Lessons
- From dependency-fp09-r04: Extrude walls before cutting openings to ensure structural integrity
- From dependency-fp09-r05: Resolve door positions before cutting to ensure accurate mapping
- From dependency-fp09-r10: Ensure structural base preparation (plan assembly and axis processing) is complete before wall operations

## Execution Checklist
1. [Inspect] Check if `assembled_plan` is available. If not:
   - Use `stitch_sheets` with `source_sheets` to create a unified plan
2. [Extract] Run `extract_wall_axes` on `assembled_plan` to identify wall axes
3. [Process] Execute `split_intersections` to refine axes at crossings
4. [Build] Use `build_wall_footprints` to create wall base geometry
5. [Extrude] Run `extrude_walls` to generate full-height `wall_solids`
6. [Map] Execute `resolve_door_positions` to locate scheduled openings
7. [Cut] Use `cut_openings` on `wall_solids` to create `walls_with_openings`
8. [Submit] Use `publish` when `walls_with_openings` is confirmed in inventory

## Cautions
- Avoid repeating calibration or stitching steps after structural base preparation
- Ensure `wall_solids` is available before attempting to cut openings
- Verify `door_positions` are resolved before cutting to maintain accuracy
- Do not attempt to publish until `walls_with_openings` is confirmed in inventory

Current observations and environment feedback always override this skill.