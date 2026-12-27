# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using calibrated drawing fragments, wall axes, and existing wall data.

## Possible Strategies
1. Confirm calibration of drawing fragments (east/west sheets and mosaic) is complete.
2. Use wall axes and wall solids to identify opening positions.
3. Apply the `resolve_door_positions` tool to generate door coordinates.

## Retrieved Lessons
- The `resolve_door_positions` tool is the only producer of `door_positions` (required output).
- Calibration steps (`calibrate_east_sheet`, `calibrate_west_sheet`, `calibrate_mosaic`) must precede door positioning.
- Wall axes (`wall_axes`) and wall solids (`wall_solids`) are critical inputs for this step.

## Execution Checklist
1. **Inspect inventory**: Confirm `wall_axes`, `wall_solids`, and calibrated fragments (`east_metric`, `west_metric`, `metric_mosaic`) are available.
2. **Execute processing**: Call `resolve_door_positions` to generate `door_positions`.
3. **Verify output**: Ensure `door_positions` appears in `available_outputs`.
4. **Publish result**: Use `publish` to deliver the final output when all requirements are met.

## Cautions
- Avoid repeating calibration or wall construction steps already completed.
- If `resolve_door_positions` fails (e.g., missing inputs), the task cannot proceed without additional calibration.
- Resource constraints (work units) may limit the ability to execute this step if insufficient.

Current observations and environment feedback always override this skill.