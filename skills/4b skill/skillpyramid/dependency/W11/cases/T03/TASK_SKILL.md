# Produce Assembly-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:assemble_unit` by directly executing the `assemble_unit` tool, as no prerequisites are required based on the starting stock status.

## Possible Strategies
1. **Direct Execution**: Since no processing operations have been performed on the supplied stock, the `assemble_unit` tool can be executed directly to produce the required output.
2. **Validation**: Use `inspect` to confirm the availability of required inputs (e.g., `treat_core` from starting stock) before proceeding.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Ensures all outputs in the acceptance rule are fulfilled before submission.
- **dependency-w11-r05**: Confirms that `treat_core` is available in starting stock, allowing `assemble_unit` to be completed without additional core treatment.

## Execution Checklist
1. **Check Starting Stock**: Confirm that `treat_core` is available (as per starting stock) to support the assembly process.
2. **Run Assemble Unit**: Execute the `assemble_unit` tool to generate `output:assemble_unit`.
3. **Validate Outputs**: Use `inspect` to verify that `output:assemble_unit` is in `available_outputs`.
4. **Submit**: Use `finish_work_order` to submit the completed product, ensuring all acceptance criteria are met.

## Cautions
- **No Redundant Operations**: Avoid repeating completed operations or missing prerequisites, as this scraps the workpiece.
- **Resource Management**: Ensure sufficient work units (24 available) are reserved for processing and submission.
- **Submission Timing**: Submit only after confirming `output:assemble_unit` is fully generated and validated.

Current observations and environment feedback always override this skill.