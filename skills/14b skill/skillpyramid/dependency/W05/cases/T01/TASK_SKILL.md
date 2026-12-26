# Assembly-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production for the assembly-station output (output:assemble_unit) when starting stock contains no prior processing.

## Possible Strategies
Directly execute the assembly station operation to generate the required output since no prerequisites are indicated in the starting stock. Verify output availability before submission.

## Retrieved Lessons
- **dependency-w05-r05**: Confirms that `assemble_unit` may require prior completion of `treat_core`, `form_core`, and `shape_joint` in some contexts, but this trajectory suggests those steps may not be required when starting stock is unprocessed.
- **dependency-w05-r14**: Highlights that `assemble_unit` requires `shape_joint` (not `activate_joint`) as a prerequisite, but this case's starting stock lacks any prior processing, necessitating verification.

## Execution Checklist
1. **Inspect** the workpiece to confirm no prior processing exists (starting_stock: "No listed processing operation has been performed").
2. **Execute** `assemble_unit` to produce `output:assemble_unit` directly, assuming no hidden prerequisites are required based on the starting_stock.
3. **Inspect** again to verify `output:assemble_unit` is available in available_outputs.
4. Use **finish_work_order** to submit the completed work order once the target output is confirmed.

## Cautions
- Ensure no hidden prerequisites exist despite starting_stock claims (e.g., implicit dependencies on `shape_joint` or `calibrate_bench`).
- Verify output availability after processing to avoid submission errors.
- Respect work unit and call limits (24 work units, 32 remaining calls).

Current observations and environment feedback always override this skill.