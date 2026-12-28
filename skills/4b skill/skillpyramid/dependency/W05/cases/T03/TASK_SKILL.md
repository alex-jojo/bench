# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the required `output:form_core` when no prior processing operations are listed in the starting stock.

## Possible Strategies
Directly invoke the `form_core` tool as no prerequisites are indicated in the starting stock. Follow this with submission via `finish_work_order` to fulfill the target.

## Retrieved Lessons
- `form_core` (core-forming station): Directly produces the required output when no prior processing is needed.
- `finish_work_order` (product submission): Used to end the work order after the required output is achieved.

## Execution Checklist
1. **Check Resources**: Ensure sufficient work units (24 available) and calls (32 remaining) for the single-step process.
2. **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.
3. **Verify Output**: Confirm `output:form_core` is in `available_outputs` after processing.
4. **Submit via `finish_work_order`**: Use the submission tool to end the work order once the required output is achieved.

## Cautions
- No prerequisites are listed in the starting stock, so direct execution of `form_core` is safe.
- Ensure no missing prerequisites or resource constraints invalidate the workpiece.
- If `form_core` fails, no further steps can be taken, and the workpiece is discarded.
- Always use `finish_work_order` after successful completion of the required output.