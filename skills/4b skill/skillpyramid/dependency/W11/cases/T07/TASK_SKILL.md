# Calibrate Bench Direct

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Perform direct calibration of the bench using the pre-available activated joint output to meet the target requirement.

## Possible Strategies
1. **Direct Calibration**: Run the `calibrate_bench` tool directly since the required input (activated joint) is already present in the starting stock.
2. **Immediate Submission**: After successful calibration, submit the output via `finish_work_order` as the target is met.

## Retrieved Lessons
- **dependency-w11-r09**: Calibrate_bench is part of a sequential pipeline but can be executed directly when prerequisites (activated joint) are available.
- **sequential-product-delivery-pipeline**: Direct submission after processing is valid when all required outputs are achieved.

## Execution Checklist
1. **Run Calibration**: Execute `calibrate_bench` to produce the calibrated fixture output. This step requires the activated joint (already present in starting stock).
2. **Verify Output**: Confirm the output `output:calibrate_bench` is available in `available_outputs` after processing.
3. **Submit Product**: Use `finish_work_order` to submit the completed product, as the target is fulfilled.

## Cautions
- **Prerequisite Check**: Ensure the activated joint is present (already confirmed in starting stock).
- **No Redundant Steps**: Avoid unnecessary processing (e.g., shaping joints or packaging) as the target is achieved directly via calibration.
- **Single-Use Constraint**: Do not re-run `calibrate_bench` after completion, as it is single-use.

Current observations and environment feedback always override this skill.