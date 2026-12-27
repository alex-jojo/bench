# Calibrate Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the calibrate_bench tool to produce the required calibrated fixture output when the activated joint is available in starting stock.

## Possible Strategies
- Directly apply the calibrate_bench tool since the activated joint is pre-supplied.
- Submit the output via finish_work_order once calibration is complete.

## Retrieved Lessons
- **sequential-processing-for-product-delivery**: Direct tool use when prerequisites are met.
- **dependency-w12-r14**: Calibration requires treated core and formed core, but activated joint suffices here.

## Execution Checklist
1. **Verify Prerequisites**: Confirm the activated joint is present in starting stock.
2. **Run Calibration**: Execute `calibrate_bench` to generate `output:calibrate_bench`.
3. **Submit Output**: Use `finish_work_order` to end the work order after calibration is complete.

## Cautions
- Ensure the activated joint is available before initiating calibration.
- No additional steps (e.g., shape_joint, assemble_unit) are required beyond calibrate_bench.
- Monitor work units and remaining calls to avoid resource exhaustion.