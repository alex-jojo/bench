# Calibrate Fixture with Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the calibrate_bench tool to produce the required calibrated fixture output when the treated core is already available in the starting stock.

## Possible Strategies
- Directly run the calibrate_bench tool since the treated core is pre-supplied and no other processing steps are needed for the target output.

## Retrieved Lessons
- **calibrate_bench**: Directly produces the calibrated fixture output when its inputs are met.
- **dependency-w02-r05**: Confirms that fixture calibration (calibrate_bench) is a standalone step when the treated core is present.
- **sequential-core-assembly-pattern**: Highlights that calibrate_bench can be executed independently if no other toolchain dependencies are required.

## Execution Checklist
1. **Check Available Inputs**: Confirm the treated core is present in the starting stock (already verified).
2. **Run calibrate_bench**: Execute the calibration tool to generate the calibrated fixture output.
3. **Submit via finish_work_order**: Use the submission tool to end the work order once the output is available.

## Cautions
- Assumes the treated core is already present and no other processing steps (e.g., form_core, shape_joint) are required.
- If the calibrate_bench tool requires additional inputs not explicitly stated, the workpiece may be scrapped.
- Always verify the output is available before submission to avoid failed acceptance.