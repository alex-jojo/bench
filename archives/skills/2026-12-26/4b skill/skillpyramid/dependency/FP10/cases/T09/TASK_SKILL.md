# Complete Floor and Wall Model with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a floor-plan model with integrated walls, rooms, and scheduled door openings using available drawing fragments and calibration tools.

## Possible Strategies
1. **Initial Inventory Check**: Confirm available outputs (e.g., `assembled_plan`, `source_sheets`) and starting stock.
2. **Hierarchical Processing**: Build floor slabs, extrude walls, resolve door positions, and cut openings in sequence.
3. **Calibration**: Use `calibrate_mosaic` to ensure alignment between fragments.
4. **Final Validation**: Publish the complete model only when all required artifacts are confirmed.

## Retrieved Lessons
- **sequential-floor-plan-construction**: Ensure hierarchical processing of walls, rooms, and openings.
- **dependency-fp10-r14**: Manage resources and confirm all required outputs before submission.
- **dependency-fp10-r19**: Follow assembly sequencing to generate `walls_with_openings` and `door_positions`.

## Execution Checklist
1. **Confirm Initial Inventory**: Use `inspect` to verify `assembled_plan`, `source_sheets`, and other starting stock.
2. **Calibrate Mosaic**: Run `calibrate_mosaic` to produce `metric_mosaic` (required for final validation).
3. **Build Floor Slabs**: Execute `build_floor_slabs` to generate `floor_slabs`.
4. **Extrude Walls**: Apply `extrude_walls` to create `wall_solids`.
5. **Resolve Door Positions**: Use `resolve_door_positions` to locate openings in model coordinates.
6. **Cut Openings**: Run `cut_openings` to produce `walls_with_openings`.
7. **Final Calibration**: Ensure `metric_mosaic` is confirmed (from `calibrate_mosaic`).
8. **Publish**: Use `publish` only when all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `metric_mosaic`) are in the confirmed inventory.

## Cautions
- Avoid repeating already completed steps (e.g., `extrude_walls` or `cut_openings`).
- Ensure `door_positions` are resolved before `cut_openings` to prevent misalignment.
- If `assembled_plan` is already in starting stock, calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`) may be skipped unless explicit alignment is required.
- Always verify the presence of `metric_mosaic` before submission to meet validation criteria.