# Floor-Wall Model Completion

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate a complete floor-plan model with room floors and walls containing all scheduled door openings, using calibrated drawing fragments and wall network preparation.

## Possible Strategies
1. Calibrate drawing fragments and assemble plan
2. Prepare wall network and resolve door positions
3. Extrude walls and cut openings
4. Construct floor slabs
5. Verify inventory and publish

## Retrieved Lessons
- wall-network-and-door-position-preparation: Establishes connected wall network and resolved door positions as prerequisite for openings
- dependency-fp10-r17: Integrates wall openings after network preparation
- dependency-fp10-r16: Ensures extrusion occurs before opening cuts
- dependency-fp10-r02: Maintains required sequence for opening operations

## Execution Checklist
1. [Inspect inventory] Confirm starting_stock contains source_sheets
2. Calibrate east and west fragments (calibrate_east_sheet, calibrate_west_sheet)
3. Stitch sheets into assembled_plan (stitch_sheets)
4. Extract wall axes (extract_wall_axes)
5. Split axes at intersections (split_intersections)
6. Weld endpoints into wall network (weld_endpoints)
7. Resolve door positions (resolve_door_positions)
8. Extrude walls to full height (extrude_walls)
9. Cut scheduled openings (cut_openings)
10. Build room floor slabs (build_floor_slabs)
11. [Inspect inventory] Verify presence of floor_slabs and walls_with_openings
12. Publish complete_model (publish)

## Cautions
- Must maintain processing order: extrude_walls must precede cut_openings
- Repeating operations voids the candidate
- Inventory verification required before submission
- Door positions must be resolved before final cut operations
- All operations are single-use and cannot be repeated

Current observations and environment feedback always override this skill.