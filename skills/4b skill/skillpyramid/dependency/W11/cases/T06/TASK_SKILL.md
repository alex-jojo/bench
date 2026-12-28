# Produce Formed Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the "formed core output" by directly executing the `form_core` tool when no prior processing operations are required, as indicated by the starting stock.

## Possible Strategies
- Execute the `form_core` tool directly since no prior processing steps are indicated in the starting stock.
- Confirm the output is available via inspection before submission.
- Use `finish_work_order` to submit the completed product.

## Retrieved Lessons
- The `form_core` tool is explicitly designed to produce the required output `output:form_core` when its input (no prior processing) is available.
- Inspection is mandatory to verify the output is available before submission.
- `finish_work_order` is the correct submission tool for this target.

## Execution Checklist
1. **Run `form_core`**: Execute the core-forming station to generate `output:form_core`.
2. **Inspect**: Verify the output is available in `available_outputs` to confirm successful processing.
3. **Submit**: Use `finish_work_order` to finalize the work order once the output is confirmed.

## Cautions
- No prior processing steps are required, but ensure the `form_core` tool is available and the work order is properly submitted after processing.
- Repeating `form_core` after completion is invalid and will scrap the workpiece.
- Always inspect after processing to confirm the output is available before submission.