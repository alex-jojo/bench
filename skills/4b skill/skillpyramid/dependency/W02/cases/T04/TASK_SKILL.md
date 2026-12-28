# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the required `output:form_core` output when no prior processing steps are required, as indicated by the starting stock.

## Possible Strategies
Directly apply the `form_core` tool to the supplied stock, as no prior operations have been performed. This aligns with the task's requirement to produce the formed core output without intermediate steps.

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Core-forming (`form_core`) is a standalone step when no prior processing is required, as confirmed by the task's starting stock state.
- **dependency-w02-r02**: When `output:treat_core` is available, `form_core` can be applied directly. While this case does not include `treat_core`, the starting stock indicates no prior operations, allowing `form_core` to be executed directly.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing operations have been performed (as per task instruction).
2. **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.
3. **Submit via `finish_work_order`**: Use the specified submission tool to end the work order once the required output is generated.

## Cautions
- **No Prerequisite Checks**: Since no prior processing is required, no additional steps (e.g., `treat_core`, `calibrate_bench`) are needed.
- **Direct Execution**: The `form_core` tool must be applied directly to the supplied stock, as the task requires only the formed core output.
- **Submission Requirement**: Ensure `finish_work_order` is used to submit the completed product, as specified in the task instructions.

Current observations and environment feedback always override this skill.