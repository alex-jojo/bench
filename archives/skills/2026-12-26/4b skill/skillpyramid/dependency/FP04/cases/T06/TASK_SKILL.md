# Resolve Door Positions in Model Coordinates

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Locate scheduled door openings in model coordinates using calibrated plan and metric data from the supplied drawing.

## Possible Strategies
1. **Direct Calibration**: Use the existing `metric_mosaic` and `assembled_plan` to directly resolve door positions without prior wall processing.
2. **Sequential Validation**: Confirm that `resolve_door_positions` is the only required step, as no prior wall processing (e.g., `extrude_walls`, `trace_rooms`) is needed for this deliverable.

## Retrieved Lessons
- **dependency-fp04-r14**: Validates that `resolve_door_positions` is a standalone step when `metric_mosaic` and `assembled_plan` are available.
- **dependency-fp04-r19**: Confirms that `resolve_door_positions` requires only model-coordinates-aligned data, not intermediate wall structures.
- **sequential-architectural-model-construction**: Guides the use of calibrated outputs (e.g., `metric_mosaic`) as direct inputs for door positioning.

## Execution Checklist
1. **Confirm Inputs**: Ensure `metric_mosaic` and `assembled_plan` are in `available_outputs` (confirmed from starting_stock).
2. **Execute Tool**: Call `resolve_door_positions` to generate `door_positions`.
3. **Verify Output**: Check that `door_positions` is confirmed in `available_outputs`.
4. **Publish**: Use `publish` only when `door_positions` is confirmed.

## Cautions
- Avoid redundant calibrations (e.g., `calibrate_east_sheet`, `calibrate_west_sheet`) if `metric_mosaic` is already available.
- Ensure no prior door processing (e.g., `cut_openings`) has occurred, as this would void the candidate.
- If `door_positions` is not generated, recheck that `metric_mosaic` provides the necessary coordinate system.

Current observations and environment feedback always override this skill.