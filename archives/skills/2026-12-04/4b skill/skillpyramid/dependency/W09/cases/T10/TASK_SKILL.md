# Product Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A standardized framework for assembling products through sequential processing of core, joint, and calibration steps, culminating in packaging and delivery.

## Possible Strategies
Use the treated core as the base, followed by joint shaping, activation, assembly, tuning, and packaging to meet delivery requirements.

## Retrieved Lessons
- **product-assembly-pattern**: Structured sequential processing of core, joint, and calibration steps.
- **structured-sequential-product-assembly**: Required outputs for delivery must be present in available_outputs.
- **dependency-w09-r08**: Validated sequence includes activate_joint, shape_joint, calibrate_bench, tune_unit, package_unit, and deliver.

## Execution Checklist
1. **Activate Joint**: Run `activate_joint` to produce the activated joint output.
2. **Shape Joint**: Run `shape_joint` to produce the shaped joint output.
3. **Assemble Unit**: Run `assemble_unit` to integrate core and joint outputs.
4. **Tune Unit**: Run `tune_unit` to meet quality specifications.
5. **Package Unit**: Run `package_unit` to prepare the product for delivery.
6. **Deliver**: Submit the packaged product via `deliver` to confirm acceptance.

## Cautions
- Ensure all prerequisites (e.g., treated core) are present before proceeding.
- Avoid repeating operations, as this scraps the workpiece.
- Calibrate fixtures (`calibrate_bench`) may be required but is not explicitly enforced in this sequence.
- Missing any required output invalidates the workpiece and ends the order.

Current observations and environment feedback always override this skill.