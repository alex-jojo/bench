# Produce Calibrated Fixture

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the calibrated fixture output by directly executing the calibration bench tool when the treated core is available in starting stock.

## Possible Strategies
1. **Direct Calibration**: Run the `calibrate_bench` tool since the treated core is already present in starting stock.
2. **Validation**: Confirm the treated core is available and no additional processing steps are required.
3. **Submission**: Use `finish_work_order` to submit the calibrated fixture output once completed.

## Retrieved Lessons
- **product-creation-workflow**: Calibration is a standalone step in the core-processing sequence when starting stock includes the treated core.
- **dependency-w01-r14**: Starting stock validation ensures no missing prerequisites for the calibration bench tool.

## Execution Checklist
1. **Check Starting Stock**: Confirm `output:treat_core` is available (already present per task context).
2. **Run Calibration Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.
3. **Inspect Outputs**: Use `inspect` to verify the presence of `output:calibrate_bench` and confirm no missing prerequisites.
4. **Submit Result**: Use `finish_work_order` to submit the calibrated fixture output for acceptance.

## Cautions
- Avoid unnecessary steps (e.g., core-forming or joint processing) as they are not required for this task.
- Ensure the calibration bench tool is executed immediately after confirming the treated core is available.
- If `inspect` reports missing prerequisites, the workpiece is scrapped; no further actions are allowed.
- The `finish_work_order` tool must be used when the calibrated fixture output meets acceptance criteria.