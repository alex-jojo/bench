# Product-Luma Production Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacture a qualified product-luma by executing core-forming, treatment, joint-shaping, activation, assembly, tuning, and packaging workflows in validated order.

## Possible Strategies
1. **Core Processing**: Execute `form_core` to generate formed core (required for product-luma).
2. **Core Treatment**: Run `treat_core` to process the core (if not pre-treated).
3. **Joint Shaping**: Use `shape_joint` to prepare the joint.
4. **Joint Activation**: Activate the joint via `activate_joint`.
5. **Assembly**: Combine components using `assemble_unit`.
6. **Calibration**: Calibrate the bench with `calibrate_bench`.
7. **Tuning**: Finalize adjustments with `tune_unit`.
8. **Packaging**: Package the unit using `package_unit`.
9. **Delivery**: Submit via `finish_work_order` when all acceptance rule outputs are validated.

## Retrieved Lessons
- **product-production-workflow-framework**: Ensures dependent tool-use sequences for product validation.
- **dependency-w10-r05**: Confirms `form_core` and `assemble_unit` are essential for product-luma.
- **dependency-w10-r08**: Validates that shaping, calibration, and tuning are critical for qualified output.

## Execution Checklist
- **Core Processing**: Run `form_core` to produce `output:form_core` (required for assembly).
- **Core Treatment**: If `output:treat_core` is not available, execute `treat_core`.
- **Joint Shaping**: Run `shape_joint` to generate `output:shape_joint`.
- **Joint Activation**: Use `activate_joint` to produce `output:activate_joint`.
- **Assembly**: Execute `assemble_unit` to combine core and joint into a unit.
- **Calibration**: Run `calibrate_bench` to ensure fixture readiness.
- **Tuning**: Perform `tune_unit` to finalize adjustments.
- **Packaging**: Use `package_unit` to prepare for delivery.
- **Delivery**: Submit via `finish_work_order` only when all required outputs (`product-luma`) are present in `available_outputs`.

## Cautions
- **Prerequisite Checks**: Ensure all prior steps (e.g., `form_core` before `assemble_unit`) are completed.
- **Work Unit Conservation**: Avoid redundant operations to preserve work units.
- **Single-Use Processing**: Do not repeat completed steps; invalidates the workpiece.
- **Submission Validation**: Only use `finish_work_order` when all acceptance rule outputs are confirmed via `inspect`.

Current observations and environment feedback always override this skill.