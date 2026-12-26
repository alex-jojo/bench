# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps in optimal order, verifying prerequisites from starting stock, and submitting the final product using the deliver tool.

## Possible Strategies
1. Verify starting stock contains required inputs (treated_core, formed_core, shaped_joint, activated_joint)
2. Execute missing processing steps in optimal order: calibrate_bench → tune_unit → assemble_unit → package_unit
3. Perform final inspection to confirm product qualification
4. Submit deliverable using deliver tool

## Retrieved Lessons
- **Calibration First**: Calibrate the bench (`calibrate_bench`) before assembly as it's a prerequisite for `assemble_unit` (from dependency-w12-r07).
- **Tune Before Assembly**: Execute `tune_unit` to ensure functional alignment before core treatment and assembly.
- **Direct Execution**: Use direct tool execution for steps with verified prerequisites (from direct-tool-execution and dependency-w12-r04).
- **Final Packaging**: Package the unit (`package_unit`) before delivery to meet delivery acceptance rules.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `treated_core`, `formed_core`, `shaped_joint`, and `activated_joint` are present via `inspect`.
2. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (required for `assemble_unit`).
3. **Tune Unit**: Run `tune_unit` to generate `output:tune_unit` (functional alignment prerequisite).
4. **Assemble Unit**: Use `assemble_unit` with `formed_core`, `treated_core`, `shaped_joint`, `activated_joint`, and `calibrate_bench` outputs.
5. **Package Unit**: Run `package_unit` to prepare the product for delivery.
6. **Final Inspection**: Use `inspect` to confirm all required outputs (`assemble_unit`, `package_unit`, and pre-existing core/joint outputs) are available.
7. **Deliver**: Submit the product using `deliver` when all acceptance criteria are met.

## Cautions
- **Resource Limits**: Monitor remaining work units (24 available) and calls (32 available) to avoid exceeding limits.
- **Prerequisite Order**: Calibrate the bench before assembly; skip tuning_unit if it's already completed.
- **No Intermediate Steps**: Directly execute tools when prerequisites are confirmed; avoid unnecessary steps like `shape_joint` if `shaped_joint` is already present.
- **Final Verification**: Always inspect before delivery to ensure all required outputs are available and valid.