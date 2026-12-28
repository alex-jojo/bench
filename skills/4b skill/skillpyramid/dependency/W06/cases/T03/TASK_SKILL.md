# Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the "formed core output" (`output:form_core`) directly via the `form_core` tool when no prior processing operations are required.

## Possible Strategies
1. **Direct Execution**: Since no prior processing has occurred (as per starting_stock), the `form_core` tool can be executed directly to produce the required output.
2. **Minimal Steps**: No intermediate steps (e.g., calibration, joint shaping) are needed, as the target output is directly producible by `form_core`.

## Retrieved Lessons
- **dependency-w06-r03**: Confirms that when no prior processing is present, the `form_core` tool can be used directly to meet the target output.
- **product-assembly-process**: Validates that `form_core` is a standalone step in core preparation when no prerequisites are available.

## Execution Checklist
1. **Check Starting Stock**: Confirm "No listed processing operation has been performed" (as per initial_observation).
2. **Execute `form_core`**:
   - Run the core-forming station to produce `output:form_core`.
   - This step consumes 1 work unit and is guaranteed to succeed with no prerequisites.
3. **Inspect Results**:
   - Verify `output:form_core` is in `available_outputs` (confirmed via inspection).
4. **Submit via `finish_work_order`**:
   - Use the submission tool to end the work order, as the target output is fully achieved.

## Cautions
- **Work Unit Usage**: Ensure sufficient work units (24 available) to execute `form_core` and submission.
- **No Repeats**: Reusing `form_core` after it has been completed will scrap the workpiece and end the order.
- **Submission Validity**: Only submit after confirming `output:form_core` is available in `available_outputs`.

Current observations and environment feedback always override this skill.