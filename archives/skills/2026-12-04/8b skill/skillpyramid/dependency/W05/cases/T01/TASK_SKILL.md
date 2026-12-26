# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) when no prior processing operations have been performed on the supplied stock.

## Possible Strategies
Directly execute the `assemble_unit` processing tool since no prior operations are required, then submit the completed output.

## Retrieved Lessons
- **dependency-w05-r05 (Assembly-Station Output Production)**: Confirms direct production is possible without prerequisites.
- **dependency-w05-r14 (Assembly-Station Prerequisites)**: Verifies no additional requirements exist due to starting_stock status.

## Execution Checklist
1. **Verify starting_stock**: Confirm no prior processing operations have been performed.
2. **Execute assemble_unit**: Run the assembly station to produce `output:assemble_unit`.
3. **Confirm successful production**: Use `inspect` to verify `output:assemble_unit` is available.
4. **Submit completed workpiece**: Use `finish_work_order` to submit the completed product.

## Cautions
- Ensure no hidden prerequisites exist despite starting_stock indication; verify through `inspect` if processing fails.
- If `assemble_unit` fails, check for missing prerequisites like `treat_core`, `form_core`, or `shape_joint` and execute those steps first.

Current observations and environment feedback always override this skill.