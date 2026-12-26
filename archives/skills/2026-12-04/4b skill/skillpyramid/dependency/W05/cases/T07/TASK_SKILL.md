# Product-Vela Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela using pre-existing core and joint outputs, followed by packaging and submission.

## Possible Strategies
1. **Calibrate the bench** to generate the required calibrated fixture for assembly.
2. **Assemble the unit** using the treated core, formed core, activated joint, and calibrated fixture.
3. **Package the assembled unit** to prepare for delivery.
4. **Submit the final product** via `finish_work_order` to complete the work order.

## Retrieved Lessons
- **dependency-w05-r14**: Assemble_unit requires treated core, formed core, calibrated fixture, and activated joint. Calibrated fixture must be generated via `calibrate_bench`.
- **dependency-w05-r09**: All required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) must be present for successful delivery.
- **dependency-w05-r11**: `form_core` requires inputs beyond starting stock, but `treat_core` is pre-supplied.

## Execution Checklist
1. **Calibrate the bench** (`calibrate_bench`) to produce `output:calibrate_bench` (required for assembly).
2. **Assemble the unit** (`assemble_unit`) using:
   - `output:treat_core` (pre-supplied)
   - `output:form_core` (pre-supplied)
   - `output:calibrate_bench` (from step 1)
   - `output:activate_joint` (pre-supplied)
3. **Package the unit** (`package_unit`) using the assembled unit.
4. **Submit the product** via `finish_work_order` to complete the work order.

## Cautions
- **Do not repeat pre-existing outputs**: `treat_core`, `form_core`, and `activate_joint` are already available; avoid redundant processing.
- **Verify resource availability**: Ensure `calibrate_bench` is executed before assembly.
- **Order matters**: `calibrate_bench` must precede `assemble_unit` to meet acceptance rules.
- **No irreversible failures**: Skipping `calibrate_bench` will prevent assembly, leading to a failed work order.

Current observations and environment feedback always override this skill.