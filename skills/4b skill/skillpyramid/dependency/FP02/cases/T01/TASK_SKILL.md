# Sequential Floor-Wall Construction

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Complete architectural floor plans by sequentially constructing floor slabs, wall footprints, and door openings, ensuring alignment and calibration of all components.

## Possible Strategies
1. Start with floor slab construction using `build_floor_slabs`.
2. Build wall footprints and extrude walls using `build_wall_footprints` and `extrude_walls`.
3. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet`.
4. Resolve door positions and cut openings using `resolve_door_positions` and `cut_openings`.
5. Stitch fragments into an assembled plan using `stitch_sheets`.
6. Verify all outputs are present before publishing.

## Retrieved Lessons
- **sequential-floor-wall-construction**: Workflow structure for sequential calibration, wall construction, and final assembly.
- **dependency-fp02-r04**: Critical need for `walls_with_openings` (from `cut_openings`) to satisfy "door openings" requirement.
- **dependency-fp02-r12**: Successful execution of steps in order produces valid `complete_model` via `publish`.

## Execution Checklist
1. **Confirm starting stock**: Ensure `assembled_plan`, `metric_mosaic`, `wall_axes`, and `split_axes` are available.
2. **Build floor slabs**: Use `build_floor_slabs` to generate `floor_slabs`.
3. **Build wall footprints**: Use `build_wall_footprints` to generate `wall_footprints`.
4. **Extrude walls**: Use `extrude_walls` to generate `wall_solids`.
5. **Calibrate fragments**: Use `calibrate_east_sheet` and `calibrate_west_sheet` to generate `east_metric` and `west_metric`.
6. **Resolve door positions**: Use `resolve_door_positions` to generate `door_positions`.
7. **Cut openings**: Use `cut_openings` to generate `walls_with_openings`.
8. **Stitch sheets**: Use `stitch_sheets` to generate `assembled_plan`.
9. **Publish**: Use `publish` only when `floor_slabs`, `walls_with_openings`, `door_positions`, and `assembled_plan` are confirmed in inventory.

## Cautions
- Do not repeat processing steps (e.g., `build_wall_footprints` after `wall_footprints` is already present).
- Verify all intermediate outputs (`floor_slabs`, `walls_with_openings`, `door_positions`, `assembled_plan`) are present before advancing.
- Monitor `work_units` and `remaining_calls` to avoid resource exhaustion.
- If `calibrate_mosaic` is in starting stock, it may eliminate the need for separate east/west calibration.
- If `walls_with_openings` is missing, the final `publish` will fail, requiring re-execution of `cut_openings`.

Current observations and environment feedback always override this skill.