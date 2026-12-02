# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A product manufacturing task requiring sequential processing steps to produce and deliver a qualified product, leveraging pre-supplied outputs and available tools.

## Possible Strategies
1. **Start with pre-supplied outputs**: Use the activated joint (already present in starting stock).
2. **Execute core processing**: Treat the core (treat_core) to generate the required output.
3. **Form the core**: Use the treated core to produce the formed core (form_core).
4. **Assemble the unit**: Combine the formed core with the activated joint to create the assembled unit (assemble_unit).
5. **Shape the joint**: Use the activated joint to produce the shaped joint (shape_joint).
6. **Calibrate the bench**: Prepare the fixture for final adjustments (calibrate_bench).
7. **Tune the unit**: Refine the assembled unit (tune_unit).
8. **Package the product**: Prepare the finished product for delivery (package_unit).
9. **Deliver the product**: Submit the completed product via the deliver tool.

## Retrieved Lessons
- **sequential-processing-pattern**: Follow a fixed order of processing steps to ensure all intermediate outputs are generated before final submission.
- **sequential-assembly-process-for-product-manufacturing**: Use pre-supplied outputs (activated joint) to streamline assembly and avoid redundant steps.
- **dependency-w08-r08**: Execute form_core, assemble_unit, calibrate_bench, tune_unit, and package_unit in sequence, leveraging pre-supplied outputs like treat_core, activate_joint, and shape_joint.

## Execution Checklist
1. **Treat Core**: Run `treat_core` to generate `output:treat_core` (required for core processing).
2. **Form Core**: Run `form_core` to produce `output:form_core` using the treated core.
3. **Assemble Unit**: Run `assemble_unit` to combine the formed core and activated joint into the assembled unit.
4. **Shape Joint**: Run `shape_joint` to process the activated joint into the shaped joint.
5. **Calibrate Bench**: Run `calibrate_bench` to prepare the fixture for final adjustments.
6. **Tune Unit**: Run `tune_unit` to refine the assembled unit.
7. **Package Unit**: Run `package_unit` to prepare the finished product for delivery.
8. **Deliver**: Use `deliver` to submit the completed product once all required outputs are validated.

## Cautions
- **Work Unit Efficiency**: Each processing step consumes 1 work unit. Plan steps to avoid exceeding available resources (24 work units).
- **Order Dependency**: Follow the exact sequence to prevent scrapping the workpiece. Repeating completed steps or skipping prerequisites is invalid.
- **Pre-Supplied Outputs**: The activated joint is already available, but treat_core must be executed as it is not in starting stock.
- **Final Submission**: Use `deliver` only when all required outputs (form_core, assemble_unit, shape_joint, calibrate_bench, tune_unit, package_unit) are present in `available_outputs`.

Current observations and environment feedback always override this skill.