# Produce Activated Joint

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the activated joint output using the joint-activation station when the treated core is pre-supplied and no additional processing steps are required.

## Possible Strategies
Directly execute the `activate_joint` tool since the treated core is already present in starting_stock and no additional processing steps are required for the target output.

## Retrieved Lessons
- **dependency-w04-r02**: Confirms the treated core is pre-supplied, allowing direct execution of `activate_joint`.
- **product-processing-workflow**: Guides direct tool execution for single-output targets when prerequisites are met.

## Execution Checklist
1. **Confirm availability**: The `treated_core` output is already present in the starting stock (as stated in the task_instruction).
2. **Run activate_joint**: Execute the `activate_joint` tool to generate the required `output:activate_joint`.
3. **Inspect**: Verify that the `output:activate_joint` is available via the `inspect` tool to confirm successful processing.
4. **Submit**: Use the `finish_work_order` tool to submit the completed product and end the work order.

## Cautions
- **Irreversible processing**: Repeating the `activate_joint` tool after it has been completed will permanently scrap the workpiece.
- **No additional prerequisites**: Only the `treated_core` is required; no other processing steps (e.g., `form_core`, `treat_core`) are necessary for this target.
- **Resource constraints**: Ensure sufficient work units (24 available) and remaining calls (32) are reserved for this single-step process.

Current observations and environment feedback always override this skill.