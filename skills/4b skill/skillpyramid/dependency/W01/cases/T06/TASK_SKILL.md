# Calibrate Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct production of the calibrated fixture output using the calibrate_bench tool when the activated joint is available in starting stock.

## Possible Strategies
Use the calibrate_bench tool directly, as its output matches the target and the activated joint is already in starting stock. No prior processing steps are required for this output.

## Retrieved Lessons
- **product-assembly-workflow**: Confirms calibrate_bench is a standalone tool in the sequence when prerequisites are met.
- **dependency-w01-r03**: Validates that the activated joint is a valid input for subsequent tools, though not required for calibrate_bench itself.
- **dependency-w01-r05**: Highlights that pre-supplied inputs (like activated joint) eliminate the need for redundant processing.

## Execution Checklist
1. Confirm the activated joint is present in starting stock (already verified).
2. Run the `calibrate_bench` tool to produce the required output.
3. Verify the output is generated via `inspect` (optional but recommended for confirmation).
4. Submit the calibrated fixture output using `finish_work_order`.

## Cautions
- Avoid running conflicting tools before calibrate_bench, as it does not depend on the activated joint.
- Ensure no prerequisites are missing for calibrate_bench (none are required per tool description).
- Submit only after confirming the output is produced, as retries scrap the workpiece.