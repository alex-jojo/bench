# Calibrate Fixture Output Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output by executing the calibrate_bench tool when the activated joint is available in starting stock.

## Possible Strategies
Execute the calibrate_bench tool directly, as its output is explicitly required by the work order. No additional steps are needed since the activated joint is already present in starting stock.

## Retrieved Lessons
- **sequential-processing-pipeline**: Execute tools in order to ensure dependencies are met.
- **product-acceptance-processing-pipeline**: Submit the output via finish_work_order after generation.

## Execution Checklist
1. **Check Prerequisites**: The activated joint output is already present in starting stock (confirmed by task instruction).
2. **Run calibrate_bench**: Execute the calibrate_bench tool to generate the required output:calibrate_bench.
3. **Submit Output**: Use finish_work_order to submit the calibrated fixture output for acceptance.

## Cautions
- Ensure the activated joint is present before running calibrate_bench (confirmed in starting stock).
- Do not repeat completed operations (e.g., calibrate_bench) as it will scrap the workpiece.
- Verify that all required outputs are present in available_outputs before submission.