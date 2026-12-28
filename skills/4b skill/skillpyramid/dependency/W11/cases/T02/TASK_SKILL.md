# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by executing the `tune_unit` tool when the required input (`activated_joint`) is available in the starting stock.

## Possible Strategies
1. Confirm the presence of `activated_joint` in the starting stock.
2. Execute the `tune_unit` tool to generate `output:tune_unit`.
3. Submit the result using `finish_work_order` once the output is confirmed.

## Retrieved Lessons
- **sequential-product-delivery-pipeline**: Emphasizes direct execution of the target tool when prerequisites are met.
- **dependency-w11-r04**: Demonstrates that `shape_joint` can be applied directly to `activated_joint` when available, mirroring the logic for `tune_unit`.
- **dependency-w11-r02**: Highlights the importance of prerequisite checks and single-use processing constraints.

## Execution Checklist
- **Check**: `activated_joint` is present in the starting stock (confirmed by the task context).
- **Action**: Run `tune_unit` to produce `output:tune_unit`.
- **Verify**: Confirm `output:tune_unit` is in `available_outputs` after processing.
- **Action**: Submit using `finish_work_order` to finalize the deliverable.

## Cautions
- Ensure no prior processing steps (e.g., `form_core`, `treat_core`) are unnecessary for this target.
- Do not reprocess completed operations (e.g., `tune_unit` after it has been run).
- Verify that `finish_work_order` is called only when `output:tune_unit` is fully achieved.

Current observations and environment feedback always override this skill.