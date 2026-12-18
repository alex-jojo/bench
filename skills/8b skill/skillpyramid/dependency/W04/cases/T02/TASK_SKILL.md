# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by sequentially executing required processing steps and submitting the completed work order.

## Possible Strategies
1. Execute `treat_core` to generate `output:treat_core` (required for `assemble_unit`).
2. Execute `form_core` to generate `output:form_core` (required for `assemble_unit`).
3. Execute `calibrate_bench` to generate `output:calibrate_bench` (required for `assemble_unit`).
4. Execute `assemble_unit` to generate `output:assemble_unit` (required for `tune_unit`).
5. Execute `tune_unit` to generate `output:tune_unit` (target deliverable).
6. Submit using `finish_work_order` to complete the work order.

## Retrieved Lessons
- **dependency-w04-r15**: Confirms `tune_unit` requires `assemble_unit` and `treat_core` as prerequisites.
- **dependency-w04-r14**: Specifies `assemble_unit` requires `form_core`, `treat_core`, and `calibrate_bench`.
- **dependency-w04-r07**: Highlights `calibrate_bench` as a potential prerequisite, but its absence in starting_stock necessitates explicit processing.
- **product-assembly-workflow**: Validates fixed step-ordering for core preparation, calibration, assembly, and tuning.

## Execution Checklist
1. **Check Starting Stock**: Confirm no prior processing has been performed (`starting_stock` is empty).
2. **Process Core Treatment**: 
   - Command: `treat_core`
   - Input: None (starting_stock is empty)
   - Output: `output:treat_core`
3. **Form Core**: 
   - Command: `form_core`
   - Input: None
   - Output: `output:form_core`
4. **Calibrate Bench**: 
   - Command: `calibrate_bench`
   - Input: None
   - Output: `output:calibrate_bench`
5. **Assemble Unit**: 
   - Command: `assemble_unit`
   - Input: `output:form_core`, `output:treat_core`, `output:calibrate_bench`
   - Output: `output:assemble_unit`
6. **Tune Unit**: 
   - Command: `tune_unit`
   - Input: `output:assemble_unit`, `output:treat_core`
   - Output: `output:tune_unit`
7. **Submit Work Order**: 
   - Command: `finish_work_order`
   - Input: `output:tune_unit`
   - Output: Work order completion

## Cautions
- **Prerequisite Dependencies**: Missing any of `form_core`, `treat_core`, or `calibrate_bench` will fail `assemble_unit`.
- **Resource Constraints**: Requires 5 work units (1 per step) and sufficient remaining calls (minimum 6 for submission).
- **Order Sensitivity**: Steps must follow core preparation → calibration → assembly → tuning to avoid missing prerequisites.
- **Submission Tool**: Always use `finish_work_order` for final submission, not `deliver` (delivery requires packaging, which is not needed here).

Current observations and environment feedback always override this skill.