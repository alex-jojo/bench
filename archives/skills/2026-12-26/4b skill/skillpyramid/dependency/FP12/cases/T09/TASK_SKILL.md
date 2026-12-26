# Floor Plan with Door Openings

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a complete architectural floor plan model with integrated rooms, walls, floor slabs, and door openings through sequential processing and calibration.

## Possible Strategies
1. Start with the provided `assembled_plan` and `source_sheets` from starting stock
2. Build floor slabs using room boundaries
3. Generate full-height wall solids through extrusion
4. Calibrate east and west fragments for metric alignment
5. Resolve door positions in model coordinates
6. Cut openings in wall solids to create walls_with_openings
7. Publish the complete model when all required artifacts are confirmed

## Retrieved Lessons
- **Sequential workflow**: Follow the order of `extrude_walls` → `resolve_door_positions` → `cut_openings` to ensure wall solids exist before openings are applied
- **Resource management**: Use `assembled_plan` as the base for calibration and stitching
- **Validation**: Confirm presence of `floor_slabs`, `wall_solids`, `door_positions`, and `assembled_plan` before publishing

## Execution Checklist
1. Confirm starting inventory contains `assembled_plan` and `source_sheets`
2. Build floor slabs using `build_floor_slabs` (produces `floor_slabs`)
3. Extrude walls to create full-height solids using `extrude_walls` (produces `wall_solids`)
4. Calibrate east and west fragments using `calibrate_east_sheet` and `calibrate_west_sheet` (produces `east_metric`, `west_metric`)
5. Resolve door positions using `resolve_door_positions` (produces `door_positions`)
6. Cut openings in wall solids using `cut_openings` (produces `walls_with_openings`)
7. Stitch plan fragments using `stitch_sheets` (produces `assembled_plan`)
8. Verify all required outputs (`floor_slabs`, `wall_solids`, `door_positions`, `assembled_plan`) are present
9. Publish the complete model using `publish`

## Cautions
- Do not repeat completed processing steps (e.g., re-calibrate already stitched sheets)
- Ensure all inputs are present before initiating processing (e.g., wall solids must exist before resolving door positions)
- Track work units carefully to avoid exceeding the 12-unit limit
- If any required output is missing, stop processing before publishing
- The `assembled_plan` from starting stock may already contain calibrated fragments, reducing the need for additional calibration steps
- Always verify inventory contents through `inspect` before proceeding