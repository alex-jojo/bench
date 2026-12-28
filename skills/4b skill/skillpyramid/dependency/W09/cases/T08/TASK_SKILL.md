# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for transforming raw materials into finished products through core treatment, shaping, calibration, assembly, and packaging, followed by delivery.

## Possible Strategies
1. **Core Preparation**: Use `treat_core` to prepare the core material.
2. **Core Formation**: Use `form_core` to shape the core into a final form.
3. **Bench Calibration**: Run `calibrate_bench` to ensure fixture accuracy.
4. **Joint Shaping**: Apply `shape_joint` using the pre-supplied `activated_joint`.
5. **Unit Assembly**: Assemble core and joint components via `assemble_unit`.
6. **Unit Tuning**: Adjust the finished unit with `tune_unit`.
7. **Final Packaging**: Package the completed unit using `package_unit`.
8. **Delivery Submission**: Submit the finished product for acceptance via `deliver`.

## Retrieved Lessons
- **Core Processing**: `treat_core` and `form_core` are required to produce the core components (treated_core, formed_core).
- **Joint Processing**: `shape_joint` leverages the pre-supplied `activated_joint` output.
- **Calibration**: `calibrate_bench` is necessary before assembly to ensure fixture accuracy.
- **Assembly and Packaging**: `assemble_unit` and `package_unit` are critical for final product completion.
- **Delivery**: `deliver` is the final step, requiring all outputs from acceptance rules.

## Execution Checklist
1. **Check Resources**: Ensure sufficient work units (24 available) and release candidates (1 available).
2. **Run Core Treatment**: Execute `treat_core` to generate `treated_core`.
3. **Form Core**: Use `form_core` with `treated_core` to produce `formed_core`.
4. **Calibrate Bench**: Run `calibrate_bench` to generate `calibrated_fixture`.
5. **Shape Joint**: Apply `shape_joint` using the pre-supplied `activated_joint` to produce `shaped_joint`.
6. **Assemble Unit**: Use `assemble_unit` with `formed_core` and `activated_joint` to create `assembled_unit`.
7. **Tune Unit**: Run `tune_unit` on `assembled_unit` to generate `tuned_unit`.
8. **Package Unit**: Execute `package_unit` with `tuned_unit` to produce `packaged_unit`.
9. **Deliver Product**: Submit via `deliver` when all outputs are present.

## Cautions
- **Prerequisite Check**: Ensure all inputs are available before proceeding to avoid workpiece scrapping.
- **Work Unit Management**: Track usage to avoid exceeding the 24 work unit limit.
- **Order Compliance**: Follow the sequence strictly to meet acceptance rules.
- **Final Submission**: Only use `deliver` when all required outputs are present; otherwise, the work order will fail.