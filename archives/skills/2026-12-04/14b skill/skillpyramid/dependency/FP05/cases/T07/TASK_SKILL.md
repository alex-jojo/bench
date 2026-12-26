# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-deliverable: Produce `walls_with_openings` by calibrating drawing fragments, preparing a connected wall network, and executing opening-cutting operations.

## Possible Strategies
1. Calibrate east fragment if missing
2. Stitch drawing fragments into assembled plan
3. Extract and process wall axes into network
4. Extrude walls into solids
5. Resolve door positions in model
6. Cut openings in wall solids

## Retrieved Lessons
- From dependency-fp05-r10: Extrude walls and cut openings sequence requires `extrude_walls` → `resolve_door_positions` → `cut_openings`
- From dependency-fp05-r17: Wall network preparation is prerequisite for wall geometry assembly
- From dependency-fp05-r20: Metric calibration and sheet stitching are required for assembled_plan generation

## Execution Checklist
1. [Inspect inventory] Confirm availability of `source_sheets` and `west_metric` from starting_stock
2. [Calibrate east fragment] If `east_metric` is missing, execute `calibrate_east_sheet`
3. [Stitch drawing fragments] Use `stitch_sheets` to combine `source_sheets` with `west_metric` and `east_metric` (if available) to produce `assembled_plan`
4. [Extract wall geometry] Execute `extract_wall_axes` → `split_intersections` → `weld_endpoints` to generate `wall_network`
5. [Build wall footprints] Use `build_wall_footprints` to create wall base geometry
6. [Extrude walls] Run `extrude_walls` to generate `wall_solids`
7. [Resolve door positions] Execute `resolve_door_positions` to locate openings in model coordinates
8. [Cut openings] Apply `cut_openings` to produce final `walls_with_openings`
9. [Verify deliverable] Confirm `walls_with_openings` is in available_outputs before submission
10. [Publish deliverable] Use `publish` tool only when all dependencies are complete

## Cautions
- Avoid repeating calibrations: Each processing operation is single-use and cannot be repeated
- Ensure wall network completion: `weld_endpoints` must succeed before extrusion
- Verify door positioning: `resolve_door_positions` must precede `cut_openings`
- Do not bypass steps: `extrude_walls` is required to generate `wall_solids` for opening operations
- Resource constraints: With 12 work_units and 14 remaining_calls, prioritize essential operations

Current observations and environment feedback always override this skill.