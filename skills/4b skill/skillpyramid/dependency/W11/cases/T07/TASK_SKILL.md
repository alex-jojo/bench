# Calibrate Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output by directly executing the calibration process when the activated joint is available.

## Possible Strategies
The calibrated fixture output requires running the calibrate_bench tool, which is directly available in the action space. Since the activated joint is already present in starting_stock, no additional prerequisites are needed. The workflow involves executing the calibrate_bench tool and then submitting the completed product via finish_work_order.

## Retrieved Lessons
- **calibrate_bench**: Directly produces the required output without additional prerequisites.
- **finish_work_order**: Used to submit the completed product after the calibration process.

## Execution Checklist
1. Check that the activated joint is available in starting_stock (confirmed).
2. Execute the calibrate_bench tool to generate the calibrated fixture output.
3. Verify that the output:calibrate_bench is present in available_outputs via inspect.
4. Submit the completed product using the finish_work_order tool.

## Cautions
- Ensure no missing prerequisites exist before executing calibrate_bench. If resources (work_units) are insufficient, the calibration will fail.
- Confirm that the work_order_id and submission_tool match the current task parameters.
- If the calibration fails due to resource constraints, prioritize conserving work_units for critical steps.