# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Resolve scheduled door openings in model coordinates by calibrating fragments, stitching them, and using the resolve_door_positions tool.

## Possible Strategies
1. Calibrate east and west fragments to align coordinate systems.
2. Stitch fragments into a unified plan.
3. Use resolve_door_positions to generate door positions.
4. Confirm output and publish.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions`, the target deliverable.
- **calibrate_mosaic**: Ensures unified coordinate system for accurate door positioning.
- **stitch_sheets**: Integrates fragments into a single plan for calibration.

## Execution Checklist
- [ ] Calibrate east fragment using `calibrate_east_sheet` if uncalibrated.
- [ ] Calibrate west fragment using `calibrate_west_sheet` if uncalibrated.
- [ ] Stitch fragments with `stitch_sheets` to create `assembled_plan`.
- [ ] Run `resolve_door_positions` to generate `door_positions`.
- [ ] Confirm `door_positions` is in `available_outputs`.
- [ ] Use `publish` to finalize the deliverable.

## Cautions
- Ensure fragments are calibrated before stitching to avoid coordinate misalignment.
- Do not repeat calibration or resolve_door_positions if outputs are already confirmed.
- Verify all required outputs (`door_positions`) are present before publishing.