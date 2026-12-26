# Direct Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:assemble_unit` directly from starting stock when no intermediate processing steps are required.

## Possible Strategies
1. Verify available work_units (24) and release_candidates (1) are sufficient for direct execution
2. Execute `assemble_unit` tool directly since starting_stock indicates no prior processing operations
3. Inspect available_outputs to confirm successful production of `output:assemble_unit`
4. Submit finished product using `finish_work_order` for local acceptance

## Retrieved Lessons
- **direct-tool-execution**: Execute tools directly when starting_stock satisfies all input requirements
- **dependency-w12-r13**: Confirm no hidden prerequisites (like calibration or assembly) are required for `assemble_unit`
- **dependency-w12-r16**: Use `finish_work_order` for local targets instead of `deliver` when no delivery acceptance is needed

## Execution Checklist
1. **Inspect** the workpiece to confirm starting_stock state (no prior operations)
2. **Execute** `assemble_unit` tool to produce `output:assemble_unit`
3. **Inspect again** to verify `output:assemble_unit` is available in available_outputs
4. **Submit** using `finish_work_order` to complete the work order

## Cautions
- Ensure no hidden prerequisites (e.g., calibration, assembly) are required for `assemble_unit`
- Verify work_units (24) are sufficient for the operation
- Confirm `assemble_unit` is listed in action_space before execution
- Do not execute if starting_stock contains unlisted processing operations

Current observations and environment feedback always override this skill.