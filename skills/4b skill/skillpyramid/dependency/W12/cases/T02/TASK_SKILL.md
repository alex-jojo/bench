# Tune-Station Output Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the tuning-station output by directly executing the tuning station processing when the activated joint is available in the starting stock.

## Possible Strategies
1. **Direct Execution**: Since the activated joint is already present in the starting stock, directly run the tuning station to produce the required `output:tune_unit`.
2. **Submission**: Once the tuning-station output is generated, submit the completed product using the `finish_work_order` tool.

## Retrieved Lessons
- **Sequential Processing**: Follow the order of operations required by the product acceptance rules (e.g., `tune_unit` must come after `activate_joint`).
- **Input Availability**: Confirm that all prerequisites (e.g., `activate_joint`) are present in the starting stock before initiating processing.
- **Direct Output Production**: When the required input is available, execute the target processing step without unnecessary intermediate steps.

## Execution Checklist
1. **Check Prerequisites**: Ensure the `activated_joint` output is present in the starting stock.
2. **Run Tuning Station**: Execute the `tune_unit` processing tool to generate the `output:tune_unit`.
3. **Submit for Acceptance**: Use the `finish_work_order` tool to submit the completed product for final acceptance.

## Cautions
- **Prerequisite Check**: If the `activated_joint` is missing, the tuning station processing will fail, permanently invalidating the workpiece.
- **Resource Constraints**: Ensure sufficient work units are available for the `tune_unit` processing step.
- **Submission Timing**: Submit only after successfully generating the `output:tune_unit` to avoid rejection due to incomplete processing.