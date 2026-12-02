# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured sequence of tool-based processing to produce and deliver a qualified product, leveraging pre-supplied outputs and required tools.

## Possible Strategies
1. **Core Preparation**: Use `treat_core` to process the core (required for forming).
2. **Core Formation**: Apply `form_core` to generate the formed core output.
3. **Joint Shaping**: Run `shape_joint` after activating the joint (already present in starting stock).
4. **Unit Assembly**: Execute `assemble_unit` to create the assembly-station output.
5. **Bench Calibration**: Perform `calibrate_bench` to produce the calibrated fixture output.
6. **Unit Tuning**: Use `tune_unit` to achieve the tuning-station output.
7. **Final Packaging**: Complete `package_unit` to generate the packaging-station output.
8. **Delivery Submission**: Use `deliver` to submit the fully assembled product when all required outputs are present.

## Retrieved Lessons
- **product-assembly-workflow-pattern**: Ensures sequential processing through core treatment, forming, assembly, joint shaping, calibration, tuning, and packaging.
- **dependency-w10-r09**: Validates the sequence `form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver` when starting stock includes `output:activate_joint` and `output:treat_core`.
- **dependency-w10-r08**: Confirms that all outputs from `treat_core`, `form_core`, `assemble_unit`, `shape_joint`, `tune_unit`, and `package_unit` are required for delivery.

## Execution Checklist
1. **Run `treat_core`** to produce the treated core output (required for forming).
2. **Run `form_core`** to generate the formed core output using the treated core from step 1.
3. **Run `shape_joint`** to produce the shaped joint output using the activated joint from starting stock.
4. **Run `assemble_unit`** to create the assembly-station output.
5. **Run `calibrate_bench`** to produce the calibrated fixture output.
6. **Run `tune_unit`** to achieve the tuning-station output.
7. **Run `package_unit`** to generate the packaging-station output.
8. **Run `deliver`** to submit the fully assembled product when all required outputs are present in `available_outputs`.

## Cautions
- Do not repeat processing steps; ensure all prerequisites are met before proceeding.
- Verify that `treat_core` is executed first to generate the treated core output, as it is not present in starting stock.
- Confirm that all required outputs (`output:form_core`, `output:assemble_unit`, `output:package_unit`, etc.) are present in `available_outputs` before submitting via `deliver`.
- If `inspect` is used, ensure it confirms the availability of all required outputs before final submission.