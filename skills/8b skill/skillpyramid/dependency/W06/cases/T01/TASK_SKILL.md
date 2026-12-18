# Produce Assembly-Station Output Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by directly executing the `assemble_unit` tool when no prerequisites are required in starting_stock.

## Possible Strategies
Execute the `assemble_unit` tool directly since starting_stock has no prior processing operations. This aligns with the task's requirement to generate the assembly-station output without intermediate steps.

## Retrieved Lessons
- **dependency-w06-r13**: Confirms direct execution of `assemble_unit` is valid when starting_stock lacks prerequisites.
- **dependency-w06-r05**: Demonstrates that `assemble_unit` can be executed directly if `output:activate_joint` is present in starting_stock (implicitly assumed here).
- **dependency-w06-r17**: Reinforces leveraging direct-tool-execution when prerequisites are satisfied, which applies here as no prerequisites are missing.

## Execution Checklist
1. **Verify starting_stock**: Confirm no prior processing operations have been performed (as stated in task_instruction).
2. **Execute assemble_unit**: Run the assembly station to produce `output:assemble_unit`.
3. **Submit workpiece**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Ensure no hidden prerequisites exist in starting_stock (e.g., `output:activate_joint` may be assumed present based on retrieved lessons).
- Avoid unnecessary tool execution if prerequisites are not explicitly met.
- Direct execution is valid only when no intermediate steps are required, as confirmed by the task's starting_stock state.

Current observations and environment feedback always override this skill.