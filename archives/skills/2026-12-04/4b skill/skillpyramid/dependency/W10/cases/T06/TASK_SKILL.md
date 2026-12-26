# Form Core Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the core-forming process to generate the required `output:form_core` output when no prior processing operations are indicated in the starting stock.

## Possible Strategies
Directly apply the `form_core` tool to produce the target output, as no prerequisite processing steps are needed based on the starting stock status.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Confirms that `form_core` is a standalone step when no prior operations are required.
- **dependency-w10-r02**: Validates that `form_core` is the correct tool for producing `output:form_core` when `treat_core` is not pre-supplied.

## Execution Checklist
1. **Check starting stock**: Confirm no prior processing operations are listed (as per the task instruction).
2. **Run form_core**: Execute the core-forming station to generate `output:form_core`.
3. **Submit via finish_work_order**: Use the specified submission tool to end the work order after the target output is achieved.

## Cautions
- Ensure no prerequisite processing steps are missing, as the workpiece will be scrapped if any required inputs are absent.
- Only use `form_core` when the starting stock does not include pre-supplied outputs that would otherwise enable alternative workflows.
- Verify that `finish_work_order` is the correct submission tool for this target, as per the task configuration.

Current observations and environment feedback always override this skill.