# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by executing the required processing steps in sequence, leveraging pre-existing starting stock and completing missing operations.

## Possible Strategies
1. **Joint Processing**: Run `activate_joint` or `shape_joint` to generate the joint output (activated/shaped joint).
2. **Assembly**: Use `assemble_unit` to combine the treated core and joint into a unit.
3. **Calibration**: Run `calibrate_bench` to ensure fixture readiness.
4. **Tuning**: Execute `tune_unit` to finalize adjustments.
5. **Submission**: Submit via `finish_work_order` once all required outputs are validated.

## Retrieved Lessons
- **product-production-workflow-framework**: Validates the sequential order of core, joint, and tuning steps.
- **dependency-w10-r08**: Confirms that joint activation/shaping is required before tuning.
- **dependency-w10-r07**: Emphasizes that calibration is critical for successful tuning.

## Execution Checklist
- **Check**: Starting stock includes `output:treat_core` and `output:form_core` (core processed).
- **Check**: No joint processing has been performed (joint is unprocessed).
- **Action**: Run `activate_joint` to produce `output:activate_joint`.
- **Action**: Run `assemble_unit` to combine core and joint into a unit.
- **Action**: Run `calibrate_bench` to generate `output:calibrate_bench`.
- **Action**: Run `tune_unit` to produce `output:tune_unit`.
- **Action**: Submit via `finish_work_order` when all outputs in the acceptance rule are validated.

## Cautions
- Ensure joint processing (`activate_joint` or `shape_joint`) is completed before tuning.
- Verify that calibration (`calibrate_bench`) is included in the workflow to meet acceptance criteria.
- No prior processing steps (e.g., `form_core`, `treat_core`) are missing as they are pre-validated in the starting stock.
- Work units and tool availability must support all required processing steps.