# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A product-delivery task requiring sequential assembly, tuning, packaging, and final delivery using pre-supplied treated_core and formed_core outputs.

## Possible Strategies
1. Use pre-existing treated_core and formed_core as starting points
2. Execute assemble_unit to create assembly-station output
3. Perform tune_unit after assembly is complete
4. Package the unit using package_unit
5. Submit via deliver when all outputs are present

## Retrieved Lessons
- **product-manufacturing-process-workflow**: Establishes core-to-delivery sequence with required outputs
- **dependency-w08-r09**: Confirms need for assemble_unit, calibrate_bench, tune_unit, and package_unit
- **dependency-w08-r10**: Validates that assemble_unit, tune_unit, and package_unit are required for delivery

## Execution Checklist
1. Check availability of form_core (pre-supplied) and shape_joint (pre-supplied)
2. Run `assemble_unit` to generate assembly-station output
3. Verify assembly output is present before running `tune_unit`
4. Execute `tune_unit` to create tuning-station output
5. Confirm tuning output is present before running `package_unit`
6. Use `package_unit` to generate packaging-station output
7. Ensure all outputs (assemble_unit, tune_unit, package_unit) are present
8. Submit via `deliver` when all requirements are met

## Cautions
- Processing steps are single-use: Repeating completed operations scraps the workpiece
- Missing prerequisites (e.g., form_core) permanently invalidates the product
- Calibration_bench may be optional but is included in the workflow
- Work units are limited (24 available); prioritize critical steps first
- Inspection is required to verify all outputs before submission
- The "deliver" tool must be used only when all acceptance criteria are met
- Starting stock includes treated_core and formed_core but not activated_joint or shaped_joint
- Work order requires "delivered" output as final status
- Independent operations (e.g., calibrate_bench) may be reordered but must be completed

Current observations and environment feedback always override this skill.