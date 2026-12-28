# Assembly-Driven Product Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by sequentially processing core components, shaping joints, assembling units, calibrating fixtures, and packaging the final product.

## Possible Strategies
Follow the mandatory sequence of core formation, joint shaping, assembly, calibration, and packaging to meet delivery requirements. Ensure all intermediate outputs are available before advancing to the next step.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Requires core preparation (form_core, treat_core), joint shaping (activate_joint, shape_joint), assembly (assemble_unit), calibration (calibrate_bench), and packaging (package_unit) in sequence.
- **dependency-w07-r10**: Successful delivery depends on completing core processing, joint shaping, assembly, calibration, and packaging in order.
- **dependency-w07-r08**: form_core is executed even if treated core is available, implying it is a required intermediate step.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core`.
2. **Treat Core**: Run `treat_core` to produce `output:treat_core`.
3. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
4. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
5. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit`.
6. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
7. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
8. **Package Unit**: Run `package_unit` to produce `output:package_unit`.
9. **Deliver Product**: Run `deliver` to submit the product for delivery acceptance.

## Cautions
- Missing prerequisites invalidate the workpiece; each processing step is single-use.
- Verify all required outputs are available before advancing to the next step.
- If `package_unit` fails, investigate unobserved prerequisites (e.g., calibration or joint activation).
- Ensure sufficient work units are available for all steps (24 units total).