# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute core formation, joint shaping/activation, assembly, calibration, tuning, packaging, and final delivery in sequence while monitoring resource constraints.

## Possible Strategies
1. **Core Formation**: Start with `form_core` to produce the foundational core output.
2. **Joint Preparation**: Sequentially run `shape_joint` and `activate_joint` to prepare joint components.
3. **Assembly**: Use `assemble_unit` with the formed core and shaped joint outputs.
4. **Calibration**: Calibrate the bench using `calibrate_bench` for precision.
5. **Finalization**: Execute `tune_unit` to finalize functional readiness and `package_unit` for delivery preparation.
6. **Submission**: Use `deliver` to submit the product once all required outputs are validated.

## Retrieved Lessons
- **Sequential Dependency**: All steps must follow the defined order to avoid prerequisite failures (e.g., `calibrate_bench` must precede `tune_unit`).
- **Resource Management**: Requires at least 24 work units for the full workflow and 32 calls for processing and submission.
- **Starting Stock**: No pre-processed outputs are available, so all steps must be executed from raw materials.
- **Validation**: Use `inspect` after each step to confirm successful processing and track available outputs.

## Execution Checklist
1. **Check Work Units**: Ensure at least 24 work units remain for processing.
2. **Form Core**: Run `form_core` to produce `output:form_core` (prerequisite for assembly).
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`.
4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
5. **Assemble Unit**: Perform `assemble_unit` using `form_core` and shaped/activated joints.
6. **Calibrate Bench**: Use `calibrate_bench` to ensure fixture precision.
7. **Tune Unit**: Execute `tune_unit` to finalize functional readiness.
8. **Package Unit**: Run `package_unit` to prepare the product for delivery.
9. **Inspect Outputs**: Verify all outputs (`form_core`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are available via `inspect`.
10. **Deliver**: Submit the product using `deliver` when all required outputs are confirmed.

## Cautions
- **Resource Limits**: Do not exceed 24 work units; incomplete steps will scrap the workpiece.
- **Order Sensitivity**: Skipping steps (e.g., omitting `calibrate_bench`) invalidates the delivery acceptance rule.
- **Starting Stock**: No pre-processed joints or cores are available; all must be generated.
- **Submission**: Only use `deliver` when all outputs are validated; incomplete submissions fail.
Current observations and environment feedback always override this skill.