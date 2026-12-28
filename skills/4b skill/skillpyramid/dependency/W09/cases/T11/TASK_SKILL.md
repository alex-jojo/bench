# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured, sequential workflow for producing and delivering a qualified product using pre-existing core materials and required processing steps.

## Possible Strategies
1. **Assemble Unit**: Use the pre-existing formed core to assemble the unit.
2. **Shape Joint**: Process the joint to achieve the required shape.
3. **Activate Joint**: Activate the joint to prepare for final assembly.
4. **Calibrate Bench**: Ensure fixtures are properly calibrated for precision.
5. **Tune Unit**: Adjust the assembled unit to meet quality standards.
6. **Package Unit**: Prepare the finished unit for delivery.
7. **Deliver Product**: Submit the completed product for acceptance.

## Retrieved Lessons
- **product-processing-workflow**: Follow sequential core processing steps to ensure interdependent outputs.
- **sequential-core-processing-workflow**: Execute steps in the correct order to meet acceptance criteria.
- **dependency-w09-r05**: Qualified product requires `form_core` and `assemble_unit` outputs, which are pre-supplied.

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` using the pre-existing `formed_core`.
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint`.
3. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.
4. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench`.
5. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.
6. **Package Unit**: Run `package_unit` to produce `output:package_unit`.
7. **Deliver Product**: Use `deliver` to submit the completed product for acceptance.

## Cautions
- **Work Unit Management**: Each processing step consumes 1 work unit. Optimize step order to avoid exceeding available work units (24 total).
- **Order Dependency**: Steps must be executed in sequence to ensure interdependent outputs (e.g., `assemble_unit` must precede `shape_joint`).
- **Redundancy Check**: Avoid reprocessing already completed outputs (e.g., `form_core` is pre-supplied, so no need to rerun).
- **Delivery Confirmation**: Only use `deliver` when all required outputs (`activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.

Current observations and environment feedback always override this skill.