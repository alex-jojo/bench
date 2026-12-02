# Assemble Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the assembly-station output (`output:assemble_unit`) by executing the required processing steps when the treated core is available in the starting stock.

## Possible Strategies
Execute the `assemble_unit` tool directly, as it is a single-step process that produces the target output. The required inputs for `assemble_unit` (formed core, shaped joint, activated joint, and calibrated fixture) are assumed to be available based on the starting stock and prior processing steps.

## Retrieved Lessons
- **dependency-w05-r02**: Confirms that the `form_core` tool can be executed after the treated core is present, generating the formed core output.
- **dependency-w05-r14**: Highlights that the `assemble_unit` requires the formed core, shaped joint, activated joint, and calibrated fixture. These are assumed to be available through prior processing steps.
- **dependency-w05-r09**: Validates the sequence of operations leading to the final delivery, including the `assemble_unit` step.

## Execution Checklist
1. **Verify Starting Stock**: Confirm that the treated core (`output:treat_core`) is present in the starting stock.
2. **Execute assemble_unit**: Run the `assemble_unit` tool to produce the assembly-station output (`output:assemble_unit`).
3. **Submit for Acceptance**: Use the `finish_work_order` tool to submit the product for acceptance, as the target output is achieved.

## Cautions
- Ensure all required inputs for `assemble_unit` are available before execution. If any prerequisites are missing, additional processing steps (e.g., `form_core`, `shape_joint`, `activate_joint`, `calibrate_bench`) must be completed first.
- The `assemble_unit` tool requires all its inputs to be present. If any are missing, the processing will fail, and the workpiece will be scrapped.
- Always inspect the available outputs and remaining resources before proceeding to confirm the state of the workpiece.

Current observations and environment feedback always override this skill.