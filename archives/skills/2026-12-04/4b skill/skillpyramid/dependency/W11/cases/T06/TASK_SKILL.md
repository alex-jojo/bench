# Produce Formed Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:form_core` by directly executing the core-forming process when no prior operations are listed in the starting stock.

## Possible Strategies
1. **Direct Execution**: Since no prior processing operations are listed in the starting stock, directly run the `form_core` tool to generate the required output.
2. **Validation**: After executing `form_core`, verify the output via `inspect` to ensure the `form_core` is in `available_outputs`.
3. **Submission**: Submit the product using `finish_work_order` once the output is confirmed.

## Retrieved Lessons
- **dependency-w11-r11**: Core formation requires prerequisites like `activated_joint` and `shaped_joint` in some workflows. However, this scenario starts with no prior operations, so these are not required here.
- **dependency-w11-r03**: Output validation ensures the required output (`form_core`) is explicitly present in `available_outputs` before submission.

## Execution Checklist
1. **Execute `form_core`**:
   - Run the core-forming station to produce `output:form_core`.
   - This step is valid as no prior operations are listed in the starting stock.
2. **Verify Output**:
   - Use `inspect` to confirm `output:form_core` is in `available_outputs`.
   - Ensure no missing prerequisites (e.g., `activated_joint`, `shaped_joint`) are required for this task.
3. **Submit via `finish_work_order`**:
   - Use the designated submission tool once the output is confirmed.

## Cautions
- **Prerequisite Check**: If `inspect` reveals missing prerequisites (e.g., `activated_joint` or `shaped_joint`), the workpiece is scrapped. Ensure these are available if required.
- **Single-Use Processing**: Repeating `form_core` after it has been executed will fail the work order.
- **Resource Constraints**: Monitor work units and remaining calls to avoid exceeding limits during execution.

Current observations and environment feedback always override this skill.