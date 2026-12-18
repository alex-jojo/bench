# Product Vela Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-vela using preexisting treated_core, formed_core, and activated_joint from starting_stock while conserving work_units and calls.

## Possible Strategies
1. Execute shape_joint to generate shaped_joint (required for assemble_unit)
2. Calibrate bench to produce calibrated_fixture (required for assemble_unit)
3. Assemble unit using form_core, treat_core, shaped_joint, activate_joint, and calibrated_fixture
4. Tune unit using assembled unit output
5. Package unit using assembled and tuned outputs
6. Submit via finish_work_order once all outputs are confirmed

## Retrieved Lessons
- **dependency-w06-r10**: Requires sequential processing of shape_joint → calibrate_bench → assemble_unit → tune_unit → package_unit
- **dependency-w06-r03**: Confirms activated_joint is already present in starting_stock
- **dependency-w06-r02**: Validates form_core and treat_core are preexisting inputs
- **dependency-w06-r17**: Requires tune_unit after assemble_unit completion
- **dependency-w06-r08**: Confirms deliver tool requires all intermediate outputs, but submission tool is finish_work_order

## Execution Checklist
1. **shape_joint** (requires no inputs, produces shaped_joint)
2. **calibrate_bench** (requires no inputs, produces calibrated_fixture)
3. **assemble_unit** (requires form_core, treat_core, shaped_joint, activate_joint, calibrated_fixture)
4. **tune_unit** (requires assemble_unit output)
5. **package_unit** (requires assemble_unit and tune_unit outputs)
6. **inspect** (verify all outputs are available before submission)
7. **finish_work_order** (submit product-vela once all required outputs are confirmed)

## Cautions
- Requires 5 work_units (1 for shape_joint, calibrate_bench, assemble_unit, tune_unit, package_unit)
- Must execute shape_joint and calibrate_bench before assemble_unit
- Cannot skip tune_unit or package_unit if product-vela requires them
- Submission via finish_work_order is mandatory, not deliver
- Ensure all prerequisites are met before each step to avoid irreversible failures