# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by completing all required processing steps, leveraging pre-existing treated_core and formed_core from starting stock.

## Possible Strategies
1. Execute sequential processing to complete all required outputs for delivery
2. Reuse pre-existing treated_core and formed_core from starting stock
3. Follow the dependency chain: activate_joint → shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit → deliver

## Retrieved Lessons
- **dependency-w02-r08**: Delivery requires shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit, and deliver in sequence
- **dependency-w02-r09**: Sequential processing (treat_core → activate_joint → calibrate_bench → form_core → shape_joint → assemble_unit → tune_unit) ensures product qualification
- **dependency-w02-r19**: Product acceptance requires all core processing outputs (treat_core, form_core, shape_joint, calibrate_bench, assemble_unit)

## Execution Checklist
1. **Check Prerequisites**: Confirm treated_core and formed_core are available from starting stock
2. **Activate Joint**: Run `activate_joint` to produce output:activate_joint
3. **Shape Joint**: Run `shape_joint` using output:activate_joint
4. **Calibrate Bench**: Run `calibrate_bench` (no additional inputs required)
5. **Assemble Unit**: Run `assemble_unit` using output:form_core from starting stock
6. **Tune Unit**: Run `tune_unit` (no additional inputs required)
7. **Package Unit**: Run `package_unit` using output:assemble_unit and output:tune_unit
8. **Deliver**: Submit using `deliver` tool after confirming all required outputs (output:shape_joint, output:calibrate_bench, output:assemble_unit, output:tune_unit, output:package_unit) and pre-existing outputs (output:treat_core, output:form_core)

## Cautions
- Ensure all processing steps are completed before submission to avoid rejection
- Monitor work units (24 available) and remaining calls (32) to optimize resource usage
- Verify all required outputs are present before using deliver tool
- Avoid repeating completed operations or skipping prerequisites to prevent workpiece scrapping