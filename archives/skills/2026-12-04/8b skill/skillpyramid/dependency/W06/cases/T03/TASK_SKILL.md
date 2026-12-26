# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing steps are required, based on the starting_stock state.

## Possible Strategies
1. Execute the `form_core` tool directly since the starting_stock indicates no prior processing has been performed.
2. Verify resource availability (work units and calls) before execution.
3. Submit the completed output using the `finish_work_order` tool once `output:form_core` is available.

## Retrieved Lessons
- **dependency-w06-r02**: Confirms that `form_core` can be executed directly if `treated_core` is present in starting_stock. However, this case explicitly states "No listed processing operation has been performed," implying `treated_core` is not available.
- **shape-joint**: Demonstrates the pattern of reusing operations (e.g., `reuse-shape-joint`) to satisfy prerequisites, but this is not applicable here as `form_core` does not require `shape_joint` based on the task description.
- **dependency-w06-r01**: Highlights the necessity of `shape_joint` for `treat_core`, but this is unrelated to the direct formation of the core.

## Execution Checklist
1. **Confirm starting_stock state**: Ensure no prior processing has been performed (as stated in the task instruction).
2. **Check resource availability**: 
   - Work units: ≥1 (minimum required for `form_core`).
   - Remaining calls: ≥1 (minimum required for `form_core` and submission).
3. **Execute `form_core`**:
   - Tool: `form_core`
   - Output: `output:form_core`
   - Cost: 1 work unit, 1 call.
4. **Verify success**:
   - Inspect `available_outputs` to confirm `output:form_core` is present.
   - Ensure no errors (e.g., "missing_processing_prerequisite").
5. **Submit deliverable**:
   - Tool: `finish_work_order`
   - Cost: 0 work units, 0 calls.
   - Ends the work order.

## Cautions
- **Assumes no prerequisites**: The task explicitly states no prior processing, but if `form_core` fails, check for hidden dependencies (e.g., `treat_core` or `shape_joint`).
- **Resource constraints**: Ensure sufficient work units (≥1) and calls (≥1) before execution.
- **Submission tool**: Use `finish_work_order` for local orders; use `deliver` for product orders with stricter acceptance rules.
- **Single-use constraint**: Repeating `form_core` after success will scrap the workpiece.

Current observations and environment feedback always override this skill.