# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps in the correct order, leveraging pre-existing outputs in starting_stock to minimize redundant processing.

## Possible Strategies
1. Verify starting_stock contains required pre-processed outputs (treated core, formed core, activated joint, shaped joint, assembly-station output)
2. Execute missing processing steps in required order: calibrate_bench → tune_unit → package_unit
3. Inspect workpiece state after each operation to confirm prerequisites
4. Submit final product for delivery

## Retrieved Lessons
- **Calibration First**: Calibrate_bench must be executed before assemble_unit (dependency-w06-r10)
- **Tuning Dependency**: tune_unit requires form_core, activate_joint, shape_joint, assemble_unit, and treat_core (dependency-w06-r17)
- **Packaging Sequence**: package_unit requires assemble_unit and tune_unit (dependency-w06-r10)
- **Direct Execution**: Use direct tool execution for steps with confirmed prerequisites (dependency-w06-r03, dependency-w06-r12)

## Execution Checklist
1. **Verify Prerequisites**: Confirm starting_stock contains treated_core, formed_core, activate_joint, shape_joint, and assembly_unit outputs
2. **Calibrate Fixture**: Execute `calibrate_bench` to produce calibrated_fixture (required for assemble_unit)
3. **Tune Unit**: Execute `tune_unit` after confirming all prerequisites (form_core, activate_joint, shape_joint, assemble_unit, treat_core) are available
4. **Package Unit**: Execute `package_unit` after tune_unit completes
5. **Deliver Product**: Use `deliver` tool once all required outputs (assemble_unit, tune_unit, package_unit) are available

## Cautions
- Ensure all prerequisite outputs are present before executing dependent operations
- Avoid repeating completed operations as it scraps the workpiece
- Verify calibrate_bench is executed before assemble_unit even if assemble_unit output is present
- Do not skip steps that are explicitly marked as required in the task rules
- Monitor remaining work_units and calls to avoid exceeding limits