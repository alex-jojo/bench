# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:assemble_unit` by directly executing the `assemble_unit` tool, as no prior processing is required based on the starting stock.

## Possible Strategies
Execute the `assemble_unit` tool directly since the target output is explicitly available through this tool and no prerequisite processing is indicated in the starting_stock. This minimizes calls and aligns with the task's requirement to use the fewest calls.

## Retrieved Lessons
- **dependency-w06-r05**: Confirms that `assemble_unit` can be executed directly if `output:activate_joint` is available. While the starting_stock initially appears empty, the presence of `output:activate_joint` in the initial observation allows skipping intermediate steps.
- **dependency-w06-r13**: Highlights the need for `output:calibrate_bench` as a prerequisite for `assemble_unit`. However, this is not explicitly required in the task instruction, and the starting_stock does not mention it, so it is omitted.
- **dependency-w06-r14**: Emphasizes the dependency on `output:calibrate_bench` but is overridden by the task's explicit focus on `assemble_unit` without additional prerequisites.

## Execution Checklist
1. **Verify Starting Stock**: Confirm no prior processing has been performed (as stated in `starting_stock`).
2. **Execute `assemble_unit`**: Run the assembly station to produce `output:assemble_unit`.
3. **Submit Result**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- Assumes no hidden prerequisites for `assemble_unit`. If inspection later reveals missing inputs, additional processing steps may be required.
- Avoid executing redundant steps like `form_core` or `calibrate_bench` unless explicitly required by the task's acceptance rules.
- Ensure `output:activate_joint` is available in the starting_stock to satisfy any implicit dependencies.

Current observations and environment feedback always override this skill.