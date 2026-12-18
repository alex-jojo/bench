# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` (tuning-station output) by leveraging pre-existing core treatment and assembly outputs from starting stock, then submit for acceptance.

## Possible Strategies
1. **Direct Execution**: Since the starting stock includes `output:assemble_unit` (assembly-station output), `output:form_core`, `output:treat_core`, `output:shape_joint`, and `output:activate_joint`, the `tune_unit` tool can be executed directly without reprocessing earlier steps.
2. **Validation**: Confirm all prerequisites for `tune_unit` are met using `inspect` to ensure `output:assemble_unit` and other required outputs are available.
3. **Submission**: Use `finish_work_order` to finalize the task once `output:tune_unit` is generated.

## Retrieved Lessons
- **dependency-w05-r16**: `tune_unit` requires `assemble_unit`, which is already present in starting stock. Core treatment (`treat_core`) and formation (`form_core`) are already fulfilled, eliminating the need for redundant steps.
- **treat-core-formation**: Core treatment is a prerequisite for assembly, but since `output:assemble_unit` is already available, this step is skipped.
- **dependency-w05-r05**: The assembly-station output is a foundational component for tuning, confirming its inclusion in starting stock.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `output:assemble_unit`, `output:form_core`, `output:treat_core`, `output:shape_joint`, and `output:activate_joint` are present (as stated in `starting_stock`).
2. **Run Tuning Station**: Execute `tune_unit` to produce `output:tune_unit` (consumes 1 work unit).
3. **Submit for Acceptance**: Use `finish_work_order` to submit `output:tune_unit` (costs 0 work units).

## Cautions
- **No Redundant Processing**: Avoid re-running `form_core`, `treat_core`, or `assemble_unit` as they are already completed.
- **Work Unit Availability**: Ensure at least 1 work unit remains for `tune_unit` (initially 24 work units available).
- **Submission Tool**: Use `finish_work_order` exclusively for submission, as `deliver` is not applicable for this target.

Current observations and environment feedback always override this skill.