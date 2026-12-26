# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by assembling, tuning, and packaging components using pre-existing outputs and required processing steps.

## Possible Strategies
1. **Assemble the Unit**: Use the pre-existing formed core and activated joint to complete the assembly.
2. **Calibrate the Bench**: Ensure proper setup for subsequent tuning steps.
3. **Tune the Unit**: Adjust the assembled unit to meet quality standards.
4. **Package the Unit**: Prepare the tuned unit for delivery.
5. **Submit for Delivery**: Finalize the product using the designated submission tool.

## Retrieved Lessons
- **product-delivery-acceptance-schema**: Ensure all outputs in the acceptance rule are present before submission.
- **product-delivery-validation-schema**: Validate deliverable completeness through required outputs.
- **dependency-w11-r07**: Sequential operations (assemble → calibrate → tune → package → deliver) are critical for success.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` using the pre-existing formed core and activated joint.
2. **Calibrate Bench**: Run `calibrate_bench` to prepare for tuning.
3. **Tune Unit**: Run `tune_unit` to adjust the assembled unit.
4. **Package Unit**: Run `package_unit` to prepare the tuned unit for delivery.
5. **Submit for Delivery**: Use `deliver` to submit the packaged product after all steps are completed and validated.

## Cautions
- **Do not repeat processing steps**: Repeating completed operations permanently scraps the workpiece.
- **Verify all outputs**: Ensure `inspect` confirms all required outputs are present before submission.
- **Order matters**: Follow the sequence of operations to avoid failure due to missing prerequisites.
- **Resource constraints**: Monitor work units and remaining calls to avoid exceeding limits.

Current observations and environment feedback always override this skill.