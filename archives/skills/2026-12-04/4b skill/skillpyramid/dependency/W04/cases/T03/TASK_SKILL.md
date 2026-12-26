# Direct Core-Forming Execution

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the `form_core` tool to produce the required `output:form_core` when no prior processing operations are needed, as indicated by the starting stock.

## Possible Strategies
- Directly run the `form_core` tool to generate the target output.
- Confirm the output via `inspect` before submission.

## Retrieved Lessons
- The `form_core` tool directly produces `output:form_core` when no prerequisites are required (as per starting_stock).
- Sequential execution of toolchain steps is valid when dependencies are met.

## Execution Checklist
1. **Check starting_stock**: Confirm no prior processing operations have been performed.
2. **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.
3. **Inspect output**: Verify `output:form_core` is available in `available_outputs`.
4. **Submit via `finish_work_order`**: End the work order when the target output is achieved.

## Cautions
- Only use this skill when starting_stock explicitly states no prior operations.
- Skipping `form_core` without needing `output:form_core` will fail the target.
- Ensure sufficient work units (at least 1) are available for processing.