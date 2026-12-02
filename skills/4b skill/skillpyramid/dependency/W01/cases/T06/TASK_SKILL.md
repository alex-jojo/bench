# Produce Calibrated Fixture

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output by executing the calibrate_bench tool when the activated joint is available in starting stock.

## Possible Strategies
1. Directly use the calibrate_bench tool to generate the required output since the activated joint is already present.
2. Submit the completed product via finish_work_order once the calibrated fixture output is produced.

## Retrieved Lessons
- **product-creation-workflow**: The calibrated fixture output is part of a sequential process that includes joint activation and calibration.
- **dependency-w01-r07**: The calibrate_bench tool is valid when starting stock includes necessary components like the activated joint.
- **dependency-w01-r04**: The activated joint is pre-supplied, allowing direct calibration without intermediate steps.

## Execution Checklist
1. **Check starting stock**: Confirm the activated joint is available (already present).
2. **Execute calibrate_bench**: Run the calibration tool to produce the calibrated fixture output.
3. **Submit via finish_work_order**: Use the submission tool to end the work order once the output is generated.

## Cautions
- Do not repeat the calibrate_bench tool after activation, as it will scrap the workpiece.
- Ensure no unnecessary processing steps are performed beyond the required calibration.
- Verify that the calibrated fixture output is present in available_outputs before submission.