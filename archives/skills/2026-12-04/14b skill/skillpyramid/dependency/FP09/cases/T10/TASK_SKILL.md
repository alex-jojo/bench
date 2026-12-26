# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate required `door_positions` output by establishing a structural base through calibration and assembly, then resolving door positions from scheduled openings.

## Possible Strategies
1. Calibrate drawing fragments to establish metric base
2. Stitch fragments into assembled plan
3. Process wall axes into network topology
4. Resolve door positions from scheduled openings

## Retrieved Lessons
- Structural base (calibrated sheets + assembled plan) must be completed before door resolution (dependency-fp09-r15)
- Wall network validation requires split axes and welded endpoints (dependency-fp09-r01)
- Sequential assembly of structural elements ensures output validity (dependency-fp09-r17)

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains source_sheets
2. Calibrate east/west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`
3. Stitch fragments into assembled plan with `stitch_sheets`
4. Extract wall axes via `extract_wall_axes`
5. Split intersections using `split_intersections`
6. Weld endpoints into wall network with `weld_endpoints`
7. Resolve door positions using `resolve_door_positions`
8. Use `publish` only when `door_positions` is confirmed in inventory

## Cautions
- Must verify structural base completion before door resolution
- Cannot repeat processing operations once completed
- Must use `inspect` to confirm inventory state before critical steps
- `cut_openings` and `extrude_walls` are not required for this task
- Direct door positioning without structural base preparation voids candidate

Current observations and environment feedback always override this skill.