# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates using calibrated drawing fragments and wall geometry.

## Possible Strategies
1. Calibrate east and west fragments to establish metric consistency
2. Stitch fragments into a unified plan frame
3. Resolve door openings using wall axes and model coordinates

## Retrieved Lessons
- Calibrate east/west sheets first (calibrate_east_sheet, calibrate_west_sheet)
- Stitch fragments into assembled_plan (stitch_sheets)
- Resolve door positions after structural preparation (resolve_door_positions)

## Execution Checklist
1. **Calibrate east fragment** (calibrate_east_sheet) to produce east_metric
2. **Calibrate west fragment** (calibrate_west_sheet) to produce west_metric
3. **Stitch sheets** (stitch_sheets) to create assembled_plan
4. **Resolve door positions** (resolve_door_positions) to generate door_positions

   - Ensure wall_axes and wall_network are available from prior steps
   - Confirm assembled_plan is in inventory before resolving doors
   - Validate door_positions is produced before publishing

## Cautions
- Missing calibration steps void the order
- Cannot re-run completed processing
- Verify all inputs are available before resolving doors
- Use `inspect` to confirm inventory state before final step

Current observations and environment feedback always override this skill.