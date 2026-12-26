# Wall Model with Scheduled Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Architectural modeling to produce `walls_with_openings` by processing source sheets and metrics through wall construction, boundary definition, and opening placement.

## Possible Strategies
1. Calibrate missing east fragment to complete metric calibration
2. Stitch fragments into a unified plan
3. Extract wall axes for structural definition
4. Build wall footprints from source data
5. Extrude walls into full-height solids
6. Resolve door positions using assembled plan
7. Cut openings in wall solids

## Retrieved Lessons
- **Extrude Walls and Cut Openings for Final Output** (dependency-fp11-r04): Requires `extrude_walls` and `cut_openings` to generate final output, with `resolve_door_positions` needed for opening placement
- **Wall Opening Workflow with Room Boundary Reuse** (dependency-fp11-r16): Shows need for `stitch_sheets` and `extract_wall_axes` when starting stock lacks assembled plan
- **Floor-Plan Model Assembly Sequence** (dependency-fp11-r14): Confirms sequential dependency: `stitch_sheets` → `extract_wall_axes` → `build_wall_footprints` → `extrude_walls`

## Execution Checklist
1. Verify `source_sheets` and `west_metric` are in inventory
2. Calibrate east fragment using `calibrate_east_sheet` (if missing `east_metric`)
3. Stitch fragments with `stitch_sheets` (requires `source_sheets`, `east_metric`, `west_metric`)
4. Extract wall axes with `extract_wall_axes` (produces `wall_axes`)
5. Build wall footprints with `build_wall_footprints` (produces `wall_footprints`)
6. Extrude walls into solids with `extrude_walls` (requires `wall_axes`)
7. Resolve door positions with `resolve_door_positions` (requires `assembled_plan`)
8. Cut openings in wall solids with `cut_openings` (produces `walls_with_openings`)
9. Confirm `walls_with_openings` exists in inventory
10. Use `publish` to submit final deliverable

## Cautions
- Ensure `east_metric` is generated before stitching sheets
- Verify `assembled_plan` is available before resolving door positions
- Do not repeat completed operations (e.g., avoid re-calibrating sheets)
- Confirm all prerequisites exist in inventory before executing each step
- If wall network is incomplete, consider using `weld_endpoints` to join endpoints
- Avoid cutting openings before wall solids are generated

Current observations and environment feedback always override this skill.