# Resolve Door Positions

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate door positions in model coordinates using the calibrated drawing fragments and assembled plan.

## Possible Strategies
1. Confirm the presence of `assembled_plan` and `metric_mosaic` in the inventory.
2. Apply the `resolve_door_positions` tool to map scheduled openings to model coordinates.
3. Verify the output `door_positions` is confirmed in `available_outputs`.
4. Use `publish` to finalize the deliverable once all requirements are met.

## Retrieved Lessons
- **resolve_door_positions**: Directly produces `door_positions` when given a calibrated plan.
- **calibrate_mosaic**: Ensures the assembled plan is properly aligned for accurate door positioning.
- **stitch_sheets**: Provides the `assembled_plan` source, which is required for calibration.

## Execution Checklist
- **Check Inventory**: Ensure `assembled_plan` and `metric_mosaic` are present in `available_outputs`.
- **Execute Tool**: Call `resolve_door_positions` to generate `door_positions`.
- **Verify Output**: Confirm `door_positions` is in `available_outputs`.
- **Submit**: Use `publish` to deliver the result when all artifacts are validated.

## Cautions
- **Input Dependency**: Do not proceed without `assembled_plan` and `metric_mosaic` in the inventory.
- **Single-Use Processing**: `resolve_door_positions` can only be called once, as it is single-use.
- **Resource Constraints**: Ensure sufficient work units remain after executing the tool.
- **Submission Timing**: `publish` must be called only after `door_positions` is confirmed in the inventory.

Current observations and environment feedback always override this skill.