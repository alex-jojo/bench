# Complete Floor and Wall Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To systematically assemble a complete architectural model incorporating floor slabs, walls with door openings, and validated room boundaries using available calibrated outputs and required processing steps.

## Possible Strategies
1. **Confirm Available Outputs**: Verify existing calibrated fragments (e.g., `assembled_plan`, `east_metric`, `west_metric`) and wall network (`wall_network`) to avoid redundant processing.
2. **Generate Missing Components**: Use `build_floor_slabs` and `build_wall_footprints` to create floor and wall footprints based on room boundaries.
3. **Integrate Door Openings**: Apply `resolve_door_positions` (already available) to locate door openings and use `cut_openings` to modify walls.
4. **Validate Model Completeness**: Ensure all required artifacts (`floor_slabs`, `walls_with_openings`, `metric_mosaic`) are confirmed in the inventory before publishing.

## Retrieved Lessons
- **architectural-model-construction-pattern-workflow**: Leverage fragment calibration, axis processing, and wall modeling to generate validated outputs.
- **dependency-fp09-r14**: Follow the sequence `split_intersections` → `weld_endpoints` → `resolve_door_positions` → `extrude_walls` → `cut_openings` for wall openings.
- **dependency-fp09-r09**: Align floor and wall modeling with room boundaries (`room_boundaries`) to ensure spatial coherence.

## Execution Checklist
1. **Inspect Inventory**: Use `inspect` to confirm available outputs (`assembled_plan`, `door_positions`, `wall_network`, `room_boundaries`) and remaining resources.
2. **Build Floor Slabs**: If `floor_slabs` is missing, execute `build_floor_slabs` using `room_boundaries` from starting stock.
3. **Build Wall Footprints**: If `wall_footprints` is missing, execute `build_wall_footprints` using `wall_axes` from starting stock.
4. **Extrude Walls**: Execute `extrude_walls` to generate `wall_solids` using `wall_network` from starting stock.
5. **Cut Openings**: Execute `cut_openings` to modify walls with door openings using `door_positions` and `wall_solids`.
6. **Publish Model**: Use `publish` only when `floor_slabs`, `walls_with_openings`, and `metric_mosaic` are confirmed in the inventory.

## Cautions
- **Avoid Redundant Calibrations**: Do not re-run `calibrate_east_sheet` or `calibrate_west_sheet` as `east_metric` and `west_metric` are already in starting stock.
- **Validate Door Positions**: Ensure `door_positions` are correctly applied to walls before cutting openings.
- **Check Resource Limits**: Monitor work units (start with 12) to avoid exceeding the allowed limit (12 units).
- **Final Validation**: Confirm all required outputs are present before submission to prevent invalid publication.

Current observations and environment feedback always override this skill.