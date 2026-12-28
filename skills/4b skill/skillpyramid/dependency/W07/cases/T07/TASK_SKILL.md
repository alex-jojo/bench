# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product through a structured sequence of core preparation, joint shaping, assembly, calibration, and packaging.

## Possible Strategies
Follow the sequence: shape the joint, assemble the unit, calibrate the bench, package the unit, and deliver the product. This sequence ensures all required outputs are met and the product is delivered as qualified.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Requires core preparation (form_core, treat_core), joint shaping (shape_joint, activate_joint), assembly (assemble_unit), calibration (calibrate_bench), and packaging (package_unit) in sequence.
- **dependency-w07-r08**: Confirms that form_core is executed despite the treated core being available, implying it is a required step even if the output is already present.

## Execution Checklist
1. **Shape the Joint**: Run `shape_joint` using the pre-supplied `output:activate_joint`.
2. **Assemble the Unit**: Run `assemble_unit` using the pre-supplied `output:form_core` and `output:treat_core`.
3. **Calibrate the Bench**: Run `calibrate_bench` to ensure compliance with acceptance rules.
4. **Package the Unit**: Run `package_unit` using the assembled unit and tuned unit.
5. **Deliver the Product**: Use `deliver` to submit the packaged product for acceptance.

## Cautions
- Ensure all required processing steps are performed in sequence; avoid redundant operations that consume work units.
- Verify that all intermediate outputs (e.g., `output:assemble_unit`, `output:tune_unit`) are available before proceeding to packaging and delivery.
- If packaging fails, investigate whether an unobserved input (e.g., calibrated fixture) is required, as the tool may depend on an additional state.