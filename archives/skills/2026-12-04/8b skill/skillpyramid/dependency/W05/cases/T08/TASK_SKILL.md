# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:assemble_unit` (assembly-station output) using the pre-existing `output:treat_core` from starting stock, then submit the completed output.

## Possible Strategies
1. Confirm `output:treat_core` is available from starting_stock
2. Execute `assemble_unit` processing directly (no intermediate steps required)
3. Submit completed output using `finish_work_order`

## Retrieved Lessons
- **dependency-w05-r05**: Direct assembly output production is valid when `output:treat_core` is present and other processing steps are not required.
- **dependency-w05-r14**: Verify `assemble_unit` prerequisites are met through `inspect` before execution.
- **sequential-processing-for-product-delivery**: Use `finish_work_order` for submission when product delivery is the target.

## Execution Checklist
1. **Confirm starting stock**: Ensure `output:treat_core` is available (already present per task instruction)
2. **Execute processing**: Run `assemble_unit` to produce `output:assemble_unit` (requires only `output:treat_core`)
3. **Submit output**: Use `finish_work_order` to submit the completed assembly-station output

## Cautions
- Assumes `output:treat_core` is the sole required input for `assemble_unit`; other processing steps like `form_core` or `shape_joint` are not needed due to starting_stock conditions
- Verify `inspect` confirms `output:treat_core` is available before proceeding
- Use `finish_work_order` instead of `deliver` since the target is a local order, not product delivery

Current observations and environment feedback always override this skill.