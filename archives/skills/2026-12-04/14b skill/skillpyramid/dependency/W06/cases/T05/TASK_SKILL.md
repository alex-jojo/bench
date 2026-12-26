# Tuning-Station Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-delivery workflow to produce the tuning-station output (`output:tune_unit`) when required prerequisites are already present in starting stock.

## Possible Strategies
Execute the tuning station process directly after confirming all prerequisites are met in starting stock. The sequence involves calibrating the bench and then running the tuning station, as this is required for acceptance rules.

## Retrieved Lessons
- **dependency-w06-r07** (Tuning-Station Output Production): Confirms the direct execution path when prerequisites are met, including the sequence `calibrate_bench` → `tune_unit`.
- **product-assembly-delivery-workflow** (L1): Provides context for submission and delivery acceptance rules, emphasizing that all outputs must be validated before submission.

## Execution Checklist
1. **Verify Starting Stock**: Confirm presence of `output:assemble_unit`, `output:treat_core`, `output:form_core`, `output:shape_joint`, and `output:activate_joint` in starting stock.
2. **Calibrate Fixture**: Execute `calibrate_bench` to produce `output:calibrate_bench` (required for `tune_unit`).
3. **Run Tuning Station**: Execute `tune_unit` to produce `output:tune_unit`.
4. **Submit**: Use `finish_work_order` to submit the completed product once all required outputs are validated.

## Cautions
- Ensure `calibrate_bench` is executed before `tune_unit` to satisfy implicit dependencies.
- Verify work units are sufficient for processing (`calibrate_bench` and `tune_unit` each consume 1 work unit).
- Confirm submission tool (`finish_work_order`) compatibility with the target output.

Current observations and environment feedback always override this skill.