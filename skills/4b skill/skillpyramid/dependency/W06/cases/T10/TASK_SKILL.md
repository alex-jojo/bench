# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for executing tool-based processing steps in a defined sequence to generate a product-vela deliverable, ensuring all required outputs meet acceptance criteria.

## Possible Strategies
1. **Core Preparation**: Execute `form_core` to generate the formed core output using the available treated core.
2. **Joint Processing**: Run `activate_joint` to produce the activated joint output, followed by `shape_joint` to generate the shaped joint output.
3. **Assembly**: Complete `assemble_unit` to integrate the core and joint components.
4. **Calibration**: Use `calibrate_bench` to validate fixture alignment.
5. **Tuning**: Apply `tune_unit` to finalize product adjustments.
6. **Packaging**: Run `package_unit` to prepare the product for delivery.
7. **Submission**: Use `deliver` only when all acceptance rule outputs are present in `available_outputs`.

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution for core preparation, joint shaping, assembly, and packaging.
- **dependency-w06-r09**: Qualified product delivery via the validated path of core formation, joint shaping, assembly, calibration, tuning, and packaging.
- **dependency-w06-r08**: Processing order validation to ensure all required outputs are generated before submission.

## Execution Checklist
1. **Form Core**: 
   - Check if `treat_core` is available (confirmed from starting stock).
   - Execute `form_core` to produce `output:form_core`.
   - Verify `form_core` is in `available_outputs`.

2. **Activate Joint**: 
   - Ensure no prior joint processing has occurred (confirmed from starting stock).
   - Execute `activate_joint` to produce `output:activate_joint`.
   - Verify `activate_joint` is in `available_outputs`.

3. **Shape Joint**: 
   - Confirm `activate_joint` is available.
   - Execute `shape_joint` to produce `output:shape_joint`.
   - Verify `shape_joint` is in `available_outputs`.

4. **Assemble Unit**: 
   - Check `form_core` and `shape_joint` are available.
   - Execute `assemble_unit` to produce `output:assemble_unit`.
   - Verify `assemble_unit` is in `available_outputs`.

5. **Calibrate Bench**: 
   - Execute `calibrate_bench` to produce `output:calibrate_bench`.
   - Verify `calibrate_bench` is in `available_outputs`.

6. **Tune Unit**: 
   - Confirm `assemble_unit` is available.
   - Execute `tune_unit` to produce `output:tune_unit`.
   - Verify `tune_unit` is in `available_outputs`.

7. **Package Unit**: 
   - Check `treat_core` and `assemble_unit` are available.
   - Execute `package_unit` to produce `output:package_unit`.
   - Verify `package_unit` is in `available_outputs`.

8. **Deliver Product**: 
   - Confirm all required outputs (`assemble_unit`, `package_unit`, `tune_unit`, `calibrate_bench`, `shape_joint`, `form_core`, `activate_joint`) are in `available_outputs`.
   - Execute `deliver` to submit the product for delivery acceptance.

## Cautions
- **Resource Management**: Track work units and ensure no steps are repeated, as this permanently scraps the workpiece.
- **Prerequisite Checks**: Verify all required outputs are available before proceeding to the next step.
- **Submission Validity**: Only submit when all acceptance rule outputs are present in `available_outputs`.
- **Order Dependency**: Follow the specified sequence to avoid irreversible failures due to missing prerequisites.
- **Work Unit Constraints**: Ensure the total work units used (7 for processing steps) do not exceed the available 24.