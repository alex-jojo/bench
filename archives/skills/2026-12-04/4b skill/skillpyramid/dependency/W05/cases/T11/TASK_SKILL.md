# Produce and Deliver Product

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by executing the necessary processing steps in the correct order, leveraging pre-supplied outputs and available tools.

## Possible Strategies
1. **Shape the Joint**: Use the pre-supplied `output:activate_joint` to produce the `shape_joint` output.
2. **Assemble the Unit**: Combine the pre-supplied `output:form_core` with the newly shaped joint to produce the `assemble_unit` output.
3. **Calibrate the Bench**: Ensure the assembly is compatible with the required fixtures by running the `calibrate_bench` tool.
4. **Tune the Unit**: Adjust the assembled unit to meet quality standards using the `tune_unit` tool.
5. **Package the Unit**: Prepare the tuned unit for delivery using the `package_unit` tool.
6. **Deliver the Product**: Submit the packaged product for delivery via the `deliver` tool.

## Retrieved Lessons
- **dependency-w05-r02**: Confirm that the `form_core` output is pre-supplied and use it as a prerequisite for assembly.
- **dependency-w05-r05**: Ensure all intermediate outputs (`shape_joint`, `assemble_unit`, etc.) are generated in sequence to meet acceptance criteria.
- **dependency-w05-r09**: Validate that all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present before delivery.

## Execution Checklist
1. **Shape the Joint**: Run `shape_joint` using the pre-supplied `output:activate_joint`.
2. **Assemble the Unit**: Run `assemble_unit` with the pre-supplied `output:form_core` and the shaped joint output.
3. **Calibrate the Bench**: Run `calibrate_bench` to ensure compatibility with the assembled unit.
4. **Tune the Unit**: Run `tune_unit` on the assembled and calibrated unit.
5. **Package the Unit**: Run `package_unit` on the tuned unit.
6. **Deliver the Product**: Run `deliver` to submit the packaged product for acceptance.

## Cautions
- **Prerequisite Checks**: Ensure all required outputs are available before proceeding to the next step.
- **Resource Management**: Monitor work units and remaining calls to avoid resource exhaustion.
- **No Repeats**: Do not re-run completed operations, as this will scrap the workpiece.
- **Order Sensitivity**: The sequence of steps (e.g., calibration before assembly) is critical to meeting acceptance criteria.
- **Delivery Conditions**: Only use `deliver` when all required outputs are present and the product meets qualification standards.

Current observations and environment feedback always override this skill.