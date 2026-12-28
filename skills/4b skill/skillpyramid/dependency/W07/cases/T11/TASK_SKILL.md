# Assembly-Driven Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by sequentially processing core components, shaping joints, assembling units, calibrating fixtures, tuning units, and packaging the final product.

## Possible Strategies
Follow the mandatory sequence of core preparation (form_core), joint shaping (shape_joint, activate_joint), assembly (assemble_unit), calibration (calibrate_bench), tuning (tune_unit), and packaging (package_unit) to meet delivery requirements. Use the `deliver` tool to submit the final product.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Enforces a structured sequence of core preparation, joint shaping, assembly, calibration, and packaging.
- **dependency-w07-r07**: Confirms the sequence `activate_joint → shape_joint → assemble_unit → tune_unit → finish_work_order` as valid, though `deliver` is used for submission.
- **dependency-w07-r08**: Highlights the necessity of `form_core` despite the presence of `treated_core` and `formed_core` in starting stock, suggesting it is part of the required workflow.

## Execution Checklist
1. **Form Core**: Run `form_core` to generate the required `output:form_core` (already present in starting stock, but required per workflow).
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
3. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
4. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`.
5. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
6. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
7. **Package Unit**: Run `package_unit` to produce `output:package_unit` (requires `assemble_unit` and `tune_unit`).
8. **Deliver**: Use `deliver` to submit the final product for acceptance.

## Cautions
- **Resource Constraints**: Track work units and calls to avoid exceeding limits. Each processing step consumes 1 work unit.
- **Single-Use Tools**: Repeating completed operations invalidates the workpiece. Ensure all steps are completed in order.
- **Missing Prerequisites**: The `package_unit` step may fail if an unobserved input (e.g., calibration) is missing. Verify all required outputs are available before proceeding.
- **Submission**: Use `deliver` only when all acceptance criteria (e.g., `output:package_unit`) are met.

Current observations and environment feedback always override this skill.