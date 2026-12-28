# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by executing the necessary processing steps in the correct order, leveraging the pre-existing treated core and completing all required outputs.

## Possible Strategies
1. **Core Processing**: Execute `form_core` to generate the formed core from the pre-existing treated core.
2. **Joint Processing**: Run `shape_joint` to produce the shaped joint.
3. **Assembly**: Use `assemble_unit` to combine the formed core and shaped joint into a unit.
4. **Calibration**: Run `calibrate_bench` to ensure fixture readiness.
5. **Tuning**: Execute `tune_unit` to finalize adjustments.
6. **Packaging**: Use `package_unit` to prepare the product for delivery.
7. **Delivery**: Submit the packaged product via `deliver` once all acceptance criteria are met.

## Retrieved Lessons
- **product-production-workflow-framework**: Ensures sequential processing of core and joint steps, followed by assembly, calibration, tuning, and packaging.
- **dependency-w10-r09**: Confirms the necessity of `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit` in order.
- **dependency-w10-r02**: Validates that `form_core` is required when the treated core is present in the starting stock.

## Execution Checklist
1. **Form Core**: Run `form_core` to generate the formed core output. Ensure the treated core is available as a prerequisite.
2. **Shape Joint**: Run `shape_joint` to produce the shaped joint output. No prerequisites required beyond the joint being available.
3. **Assemble Unit**: Run `assemble_unit` to combine the formed core and shaped joint into a unit. Confirm both outputs are present.
4. **Calibrate Bench**: Run `calibrate_bench` to produce the calibrated fixture output. This step ensures fixture readiness for subsequent steps.
5. **Tune Unit**: Run `tune_unit` to finalize adjustments on the assembled unit. Verify the unit is ready for packaging.
6. **Package Unit**: Run `package_unit` to prepare the product for delivery. Ensure the tuned unit is ready for packaging.
7. **Deliver**: Run `deliver` to submit the packaged product for acceptance. Confirm all required outputs are present in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure all required inputs are available before executing each step. Missing prerequisites will invalidate downstream operations.
- **Redundant Operations**: Avoid repeating steps that have already been completed, as this will scrap the workpiece.
- **Work Unit Constraints**: Monitor remaining work units to ensure sufficient resources for all required processing steps.
- **Order Dependency**: Steps must follow the specified sequence. Reordering may invalidate dependencies or cause the workpiece to be scrapped.
- **Final Validation**: Before delivery, verify that all outputs in the product’s acceptance rule are present in `available_outputs`.

Current observations and environment feedback always override this skill.