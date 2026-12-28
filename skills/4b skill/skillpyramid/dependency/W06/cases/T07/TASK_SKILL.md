# Product-Vela Assembly Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-vela using pre-existing core and joint components through sequential tool execution and output validation, ensuring all required outputs meet acceptance criteria.

## Possible Strategies
1. Execute `assemble_unit` to integrate core and joint components.
2. Run `tune_unit` to finalize product adjustments.
3. Package the assembled unit using `package_unit`.
4. Submit the completed product via `finish_work_order` when all acceptance rules are satisfied.

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution for core preparation, joint shaping, and final assembly.
- **dependency-w06-r18**: Validate that all required outputs (e.g., `package_unit`) are present before submission.
- **dependency-w06-r03**: Utilize pre-existing `activate_joint` output without additional steps if it meets the target.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to combine the treated core and activated joint. Confirm `output:assemble_unit` is generated.
2. **Tune Unit**: Execute `tune_unit` to adjust the assembled product. Ensure `output:tune_unit` is available.
3. **Package Unit**: Run `package_unit` to prepare the product for delivery. Verify `output:package_unit` is produced.
4. **Submit**: Use `finish_work_order` only when all required outputs (`assemble_unit`, `package_unit`) are in `available_outputs`.

## Cautions
- Avoid redundant processing of pre-existing outputs (e.g., `treat_core`, `form_core`).
- Monitor work_units: Each processing step costs 1 unit. Ensure sufficient units for `assemble_unit`, `tune_unit`, and `package_unit`.
- Confirm tool order aligns with acceptance rules. Missing prerequisites (e.g., `calibrate_bench`) may invalidate steps.
- If `package_unit` fails, recheck available_outputs for `treat_core` and `assemble_unit` before retrying.
- Submit only when all acceptance rule outputs are present in `available_outputs`.

Current observations and environment feedback always override this skill.