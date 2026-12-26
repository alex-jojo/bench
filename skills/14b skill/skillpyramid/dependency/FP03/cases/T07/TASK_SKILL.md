# Wall Model with Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver walls_with_openings by extruding walls, resolving door positions, and cutting openings

## Possible Strategies
Follow the validated workflow from dependency-fp03-r16: build_wall_footprints → extrude_walls → resolve_door_positions → cut_openings → publish, reusing room boundary tracing when wall_network is available

## Retrieved Lessons
- dependency-fp03-r04: Cut Openings in Wall Solids (provides direct path to required output)
- dependency-fp03-r16: Wall Model with Openings (shows workflow with reused room boundary tracing)
- dependency-fp03-r05: Wall Opening Preparation Workflow (emphasizes metric calibration and opening resolution)

## Execution Checklist
1. Confirm source_sheets are available in starting_stock (provided)
2. Execute `build_wall_footprints` to generate wall_footprints from source_sheets
3. Execute `extrude_walls` to generate wall_solids from wall_footprints
4. Execute `resolve_door_positions` to locate openings in model coordinates (produces door_positions)
5. Execute `cut_openings` using wall_solids and door_positions to produce walls_with_openings
6. Use `inspect` to confirm walls_with_openings is in inventory
7. Execute `publish` when all required artifacts are confirmed

## Cautions
- Avoid recalibrating already-processed metrics (west_metric is already available)
- Ensure wall_solids are generated before cut_openings
- Verify door_positions are resolved before cutting
- Respect single-use processing constraints to prevent order voiding
- Do not assume east_metric is available unless explicitly stated in starting_stock

Current observations and environment feedback always override this skill.