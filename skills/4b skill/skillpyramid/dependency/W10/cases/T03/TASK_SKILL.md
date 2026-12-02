# Produce Shaped Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute the joint-shaping process to generate the required `output:shape_joint` when no prior processing operations have been performed on the supplied stock.

## Possible Strategies
Directly apply the `shape_joint` tool to produce the target output, as no prerequisites or intermediate steps are required based on the starting_stock status.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Confirms that single-step workflows are valid when no prerequisites exist.
- **dependency-w10-r04**: Validates that `shape_joint` can be executed directly when the required input (`output:activate_joint`) is not present, as the starting_stock is empty.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing operations have been performed (as specified in the task_instruction).
2. **Execute `shape_joint`**: Run the joint-shaping station to produce `output:shape_joint`.
3. **Submit via `finish_work_order`**: Once `output:shape_joint` is generated, submit the completed product using `finish_work_order`.

## Cautions
- Ensure no prerequisite operations are missing; direct execution of `shape_joint` is valid given the starting_stock status.
- Do not attempt additional steps (e.g., `activate_joint` or `treat_core`) unless explicitly required by the acceptance rules.
- The submission tool `finish_work_order` must be used after the target output is successfully generated.

Current observations and environment feedback always override this skill.