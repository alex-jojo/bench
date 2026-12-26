# Floor-Plan Model Assembly with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a complete floor-plan model containing room floors and walls with all scheduled door openings from source sheets

## Possible Strategies
1. Assemble and calibrate source sheets into a metric-aligned plan
2. Generate wall network and room boundaries from extracted axes
3. Construct wall footprints and extrude to full height
4. Resolve door positions before cutting openings in walls
5. Build floor slabs using room boundaries
6. Verify both floor and wall deliverables before publication

## Retrieved Lessons
- **dependency-fp08-r05**: Wall model assembly requires sequential processing of network validation, door position resolution, and opening cuts
- **dependency-fp08-r16**: Floor-plan completion depends on wall network generation from source sheets and requires room boundaries for floor slabs
- **dependency-fp08-r17**: Wall model delivery requires metric calibration and room boundary data as prerequisites for door positioning

## Execution Checklist
1. Confirm starting_stock contains source_sheets
2. Execute `stitch_sheets` to assemble plan fragments (if not already present)
3. Calibrate assembled plan with `calibrate_mosaic` to ensure metric alignment
4. Extract wall axes (`extract_wall_axes`) and split intersections (`split_intersections`)
5. Weld endpoints (`weld_endpoints`) to form connected wall network
6. Trace rooms (`trace_rooms`) to define room boundaries
7. Build wall footprints (`build_wall_footprints`) using wall network
8. Extrude walls to full height (`extrude_walls`) to create wall_solids
9. Resolve door positions (`resolve_door_positions`) before cutting openings
10. Cut scheduled openings in wall_solids (`cut_openings`) to create walls_with_openings
11. Build floor slabs (`build_floor_slabs`) using room boundaries
12. Only publish when both `floor_slabs` and `walls_with_openings` are confirmed in inventory

## Cautions
- Avoid recalibrating already processed sheets (metric_mosaic must be present before wall operations)
- Ensure wall network is fully validated before resolving door positions
- Verify door positioning precedes wall opening cuts to avoid invalid geometry
- Confirm room boundaries are available before building floor slabs
- Do not reuse `calibrate_east_sheet`/`calibrate_west_sheet` when `metric_mosaic` is already present

Current observations and environment feedback always override this skill.