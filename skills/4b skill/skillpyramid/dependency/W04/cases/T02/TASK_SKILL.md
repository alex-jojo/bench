# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) directly via the `tune_unit` tool when no prior processing steps are required, as confirmed by the starting stock.

## Possible Strategies
- Directly execute `tune_unit` to generate the required output since no prior processing has been performed.
- Submit the result using `finish_work_order` to complete the work order.

## Retrieved Lessons
- **sequential-toolchain-execution-for-product-completion**: Confirm that the `tune_unit` tool can be executed directly without prerequisites when starting stock indicates no prior operations.
- **dependency-w04-r13**: Validate that the `tune_unit` target does not depend on other outputs like `assemble_unit` or `shape_joint`, as these are not required for this specific output.

## Execution Checklist
1. **Execute `tune_unit`**: Run the tuning station to produce `output:tune_unit` (no prerequisites needed, as confirmed by starting stock).
2. **Submit using `finish_work_order`**: Confirm the output meets the target and submit to end the work order.

## Cautions
- No prior processing steps are required, but verify that the `tune_unit` tool is available and correctly configured.
- Ensure the work order’s submission tool (`finish_work_order`) is used only when the output meets the acceptance criteria.
- If `inspect` is used, ensure it does not interfere with the direct execution of `tune_unit`.