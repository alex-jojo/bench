# Produce Tuning-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` directly when the `activated_joint` is present in starting_stock and no intermediate processing steps are required.

## Possible Strategies
1. Verify `activated_joint` is present in starting_stock via inspection.
2. Execute `tune_unit` processing tool directly.
3. Submit the completed product for acceptance using `finish_work_order`.

## Retrieved Lessons
- **Direct Processing with Prerequisite**: When `activated_joint` is already in starting_stock, the `tune_unit` tool can be executed directly without intermediate steps.
- **Tuning-Station Output Production**: The failure in prior trajectories was due to missing prerequisites, but this case explicitly confirms `activated_joint` is present, eliminating that dependency.

## Execution Checklist
- **Prerequisite Check**: Confirm `activated_joint` is in starting_stock via `inspect`.
- **Tool Execution**: Run `tune_unit` to generate `output:tune_unit`.
- **Submission**: Use `finish_work_order` to submit the output, ending the work order.

## Cautions
- **Hidden Dependencies**: This assumes `tune_unit` does not require additional unlisted inputs (e.g., calibration or assembly steps). If such dependencies exist, this approach will fail.
- **Resource Constraints**: Ensure sufficient work units (24 available) and calls (32 remaining) for execution and submission.

Current observations and environment feedback always override this skill.