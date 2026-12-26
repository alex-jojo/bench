# Floor-Plan Model Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Construction-modeling task to deliver a `complete_model` containing room floors, walls with door openings, and calibrated geometry from drawing fragments.

## Possible Strategies
1. Calibrate west fragment to complete metric data
2. Stitch drawing fragments into a common frame
3. Extract wall axes and construct connected wall network
4. Extrude walls into solids and cut scheduled openings
5. Build room floor slabs
6. Calibrate assembled plan for final delivery
7. Verify all required outputs before publishing

## Retrieved Lessons
- Walls with openings require extrude_walls and cut_openings after wall network construction (dependency-fp05-r04)
- Floor slabs must be built before final publication (dependency-fp05-r03)
- Model completion requires coordinated calibration of fragments (dependency-fp05-r19)

## Execution Checklist
1. Check if `west_metric` exists in inventory. If missing, run `calibrate_west_sheet`
2. Use `stitch_sheets` to combine `east_metric` and `west_metric` into `assembled_plan`
3. Run `extract_wall_axes` on `assembled_plan` to get `wall_axes`
4. Use `weld_endpoints` and `split_intersections` to create validated `wall_network`
5. Generate `wall_solids` via `extrude_walls` using `wall_network`
6. Resolve door positions with `resolve_door_positions` to get `door_positions`
7. Cut openings in walls using `cut_openings` (requires `wall_solids` and `door_positions`) to produce `walls_with_openings`
8. Build floor slabs using `build_floor_slabs` to get `floor_slabs`
9. Calibrate assembled plan with `calibrate_mosaic` (requires `assembled_plan`)
10. Confirm presence of `floor_slabs`, `walls_with_openings`, and `metric_mosaic` in inventory
11. Use `publish` to export final deliverable

## Cautions
- Avoid repeating completed operations (single-use processing)
- Ensure door_positions are resolved before cutting openings
- Calibrate_mosaic requires assembled_plan as prerequisite
- Cannot reuse incomplete or unvalidated wall_network inputs
- Output is irreversibly consumed by downstream operations

Current observations and environment feedback always override this skill.