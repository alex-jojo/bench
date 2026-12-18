# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when the starting stock does not require prior processing steps.

## Possible Strategies
1. **Verify Prerequisites**: Confirm that the starting stock does not require intermediate steps like core treatment.
2. **Execute Core Formation**: Apply the `form_core` tool directly if no prerequisites are needed.
3. **Submission**: Use `finish_work_order` to submit the completed formed core output.

## Retrieved Lessons
- **dependency-w03-r02**: If `treat_core` is present in starting stock, `form_core` can be applied directly. However, this task's starting stock indicates no prior processing, implying `treat_core` may not be available.
- **dependency-w03-r11**: `form_core` requires `treat_core` as a prerequisite. Since starting stock has no prior processing, `treat_core` must be processed first.
- **dependency-w03-r08**: Sequential processing is critical for product delivery, but this task focuses on direct core formation.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing has been performed (as stated in `starting_stock`).
2. **Run `treat_core`**: Process the core to generate `treat_core` output (required prerequisite for `form_core`).
3. **Run `form_core`**: Use the core-forming station to produce `output:form_core`.
4. **Inspect Outputs**: Verify `output:form_core` is available in `available_outputs`.
5. **Submit Work Order**: Use `finish_work_order` to submit the completed product.

## Cautions
- **Prerequisite Dependency**: If `treat_core` is missing, `form_core` will fail. Always verify prerequisites before execution.
- **Resource Constraints**: Ensure sufficient work units (24 available) to complete both `treat_core` and `form_core` steps.
- **No Redundant Steps**: Avoid unnecessary operations like `calibrate_bench` or `assemble_unit` unless required by other rules.

Current observations and environment feedback always override this skill.