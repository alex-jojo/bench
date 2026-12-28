# Calibrate Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output by executing the calibrate_bench tool and submitting the completed product via finish_work_order.

## Possible Strategies
Directly use the calibrate_bench tool to generate the required output, as its description explicitly states it generates the calibrated fixture output. No intermediate steps are needed since the tool's output matches the target.

## Retrieved Lessons
- The calibrate_bench tool's direct output matches the required_output, eliminating the need for intermediate steps.
- The starting_stock includes necessary components (formed core, shaped joint, etc.) to support the calibration process.

## Execution Checklist
1. **Run calibrate_bench**: Execute the calibration tool to produce the calibrated fixture output. No additional inputs are required as the tool's description explicitly states it generates the target output.
2. **Submit via finish_work_order**: Once the calibrated fixture output is produced, submit the completed product using the finish_work_order tool to end the work order.

## Cautions
- Ensure the calibrate_bench tool is the correct one to use and that all prerequisites (e.g., formed core) are already present in starting_stock.
- Do not attempt to repeat completed operations, as this will permanently scrap the workpiece.
- Verify that the calibrated fixture output is correctly produced before submission.