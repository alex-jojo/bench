# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To generate the `output:form_core` by executing the core-forming process and submit the result via `finish_work_order`.

## Possible Strategies
Execute the `form_core` tool to generate the required output, then submit via `finish_work_order` to complete the work order.

## Retrieved Lessons
- `form_core`: Directly produces the required output `output:form_core` when executed.
- `finish_work_order`: Submits the product for acceptance and ends the work order when the target output is achieved.

## Execution Checklist
1. **Run Core-Forming Process**: Execute the `form_core` tool to generate `output:form_core`. This step requires no prior processing as the starting stock has no prior operations.
2. **Submit for Acceptance**: Use `finish_work_order` to submit the completed product. This is valid once `output:form_core` is available in `available_outputs`.

## Cautions
- **No Prior Processing**: The task starts with a clean slate (no prior processing steps), so `form_core` must be executed first.
- **Single-Use Tools**: Once `form_core` is completed, it cannot be reused. Ensure no subsequent steps attempt to reprocess it.
- **Resource Management**: The work order has sufficient work units (24) and calls (32) to complete this task without failure.
- **Submission Validity**: `finish_work_order` is the correct submission tool here, as the target explicitly requires `output:form_core`.

Current observations and environment feedback always override this skill.