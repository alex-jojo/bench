# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-supplied formed and treated cores, shape the joint, tune the unit, package it, and deliver.

## Possible Strategies
1. Use the pre-supplied formed core (output:form_core) to assemble the unit.
2. Shape the joint using the pre-supplied activate_joint output.
3. Calibrate the bench to ensure proper alignment.
4. Tune the unit to achieve optimal performance.
5. Package the unit for delivery.
6. Submit the fully assembled product for delivery.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Ensures sequential processing through core treatment, forming, assembly, joint shaping, calibration, tuning, and packaging.
- **dependency-w10-r09**: Confirms that the sequence `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` is valid when starting stock includes `output:activate_joint` and `output:treat_core`.
- **dependency-w10-r08**: Validates that all required outputs (e.g., `output:package_unit`, `output:assemble_unit`) must be present for delivery.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the pre-supplied `output:form_core` (already present in starting stock).
2. **Shape Joint**: Run `shape_joint` using the pre-supplied `output:activate_joint` (already present in starting stock).
3. **Calibrate Bench**: Run `calibrate_bench` to produce the calibrated fixture output.
4. **Tune Unit**: Run `tune_unit` to achieve the tuning-station output.
5. **Package Unit**: Run `package_unit` to generate the packaging-station output.
6. **Deliver**: Use `deliver` to submit the fully assembled product when all required outputs are present.

## Cautions
- Ensure all steps are executed in order to avoid irreversible failures.
- Verify that `output:form_core` and `output:activate_joint` are available in starting stock before proceeding.
- Avoid redundant steps (e.g., re-running `form_core` if `output:form_core` is already present).
- Monitor remaining work units and calls to minimize resource usage.
- If `inspect` is used, confirm all outputs are present before final submission.