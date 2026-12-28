# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for producing and delivering a qualified product through core processing, joint shaping, assembly, and packaging.

## Possible Strategies
1. **Core Formation**: Use the treated core (already available) to form the core.
2. **Unit Assembly**: Assemble the unit using the assembled unit output.
3. **Joint Shaping**: Shape the joint using the shaped joint output.
4. **Joint Activation**: Activate the joint using the activated joint output.
5. **Bench Calibration**: Calibrate the bench to ensure proper alignment.
6. **Unit Tuning**: Adjust the unit to meet quality standards.
7. **Final Packaging**: Package the unit for delivery.
8. **Delivery Submission**: Submit the completed product for acceptance.

## Retrieved Lessons
- **product-processing-workflow**: Sequential core processing and final delivery steps.
- **sequential-core-processing-workflow**: Step-by-step assembly logic with interdependent outputs.

## Execution Checklist
1. **Form Core**: Run `form_core` using the available `treated_core` output. This produces `form_core`.
2. **Assemble Unit**: Run `assemble_unit` to combine core and joint components. Requires `form_core` and `shape_joint`.
3. **Shape Joint**: Run `shape_joint` to prepare the joint for activation. Requires `treated_core`.
4. **Activate Joint**: Run `activate_joint` to activate the shaped joint. Requires `shape_joint`.
5. **Calibrate Bench**: Run `calibrate_bench` to ensure fixture alignment. Required for assembly.
6. **Tune Unit**: Run `tune_unit` to adjust the finished unit. Requires `assemble_unit`.
7. **Package Unit**: Run `package_unit` to prepare the product for delivery. Requires `tune_unit`.
8. **Deliver**: Submit the packaged unit via `deliver` to complete the work order.

## Cautions
- Ensure all prerequisite outputs (e.g., `form_core`, `shape_joint`) are available before proceeding.
- Work units are limited (24), so prioritize essential steps to avoid waste.
- If any step fails due to missing prerequisites, the workpiece is permanently scrapped.
- Always inspect after completing critical steps to verify outputs.
- The `deliver` tool must be used only when all acceptance criteria are met.