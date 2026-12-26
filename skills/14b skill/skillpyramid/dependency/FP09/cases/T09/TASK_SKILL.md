# Floor-Plan Model Assembly with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construct a complete floor-plan model (`complete_model`) with room floors and walls containing all scheduled door openings, using calibrated drawing fragments and structural dependencies.

## Possible Strategies
1. Calibrate west fragment to align with east_metric
2. Stitch fragments into a unified plan
3. Process wall axes into a connected network
4. Trace rooms to define floor boundaries
5. Generate walls with openings using door positioning
6. Validate all required components before publication

## Retrieved Lessons
- Structural dependency sequencing requires calibrating fragments before axis extraction (model-assembly-structural-workflow)
- Door positioning must follow wall network completion (dependency-fp09-r08)
- Wall footprint generation precedes extrusion and opening cuts (dependency-fp09-r05)
- Room boundary tracing is prerequisite for floor slabs (dependency-fp09-r09)

## Execution Checklist
1. **Calibrate west fragment** using `calibrate_west_sheet` to produce `west_metric` (required for stitching)
2. **Stitch fragments** with `stitch_sheets` using `east_metric` (from starting_stock) and `west_metric` to create `assembled_plan`
3. **Extract wall axes** via `extract_wall_axes` from `assembled_plan`
4. **Split intersections** using `split_intersections` to process axes
5. **Weld endpoints** with `weld_endpoints` to form `wall_network`
6. **Trace rooms** using `trace_rooms` to generate `room_boundaries`
7. **Build floor slabs** with `build_floor_slabs` using `room_boundaries`
8. **Construct wall footprints** via `build_wall_footprints` (if not in starting_stock)
9. **Extrude walls** using `extrude_walls` to create `wall_solids`
10. **Resolve door positions** with `resolve_door_positions` to align openings
11. **Cut openings** in wall solids using `cut_openings` to produce `walls_with_openings`
12. **Validate inventory** contains `floor_slabs` and `walls_with_openings` before calling `publish`

## Cautions
- Repeating single-use operations (e.g., re-calibrating fragments) permanently voids the workflow
- Door positioning (`resolve_door_positions`) depends on completed `wall_network`
- Publication requires exact inventory of `floor_slabs` and `walls_with_openings`
- Work units (12 available) must cover all processing steps without exceeding resource limits

Current observations and environment feedback always override this skill.