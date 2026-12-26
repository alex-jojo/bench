# Sequential Core-Assembly and Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product using pre-existing core outputs and complete a fixed-sequence workflow to meet delivery requirements.

## Possible Strategies
Follow the fixed-sequence core-processing workflow: activate_joint → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Leverage pre-existing treated_core and formed_core from starting_stock.

## Retrieved Lessons
- **sequential-core-processing-workflow-for-qualified-product-assembly**: Fixed-sequence pattern for core-processing steps.
- **dependency-w06-r08**: Calibrate_bench is required even without starting_stock, and deliver is the submission tool.
- **dependency-w06-r09**: Core steps (form_core, shape_joint) are validated in sequence.

## Execution Checklist
1. **activate_joint**: Run joint-activation station (requires no inputs, produces `output:activate_joint`).  
2. **shape_joint**: Run joint-shaping station (requires `output:activate_joint`).  
3. **assemble_unit**: Run assembly station (requires `output:formed_core` from starting_stock and `output:shape_joint`).  
4. **calibrate_bench**: Run fixture calibration (required for qualification, produces `output:calibrate_bench`).  
5. **tune_unit**: Run tuning station (requires `output:assemble_unit`).  
6. **package_unit**: Run packaging station (requires `output:assemble_unit` and `output:calibrate_bench`).  
7. **deliver**: Submit product for delivery (requires all outputs: `assemble_unit`, `calibrate_bench`, `package_unit`).  

## Cautions
- Missing any step (e.g., skipping calibrate_bench) will scrap the workpiece.  
- Ensure work_units and calls are sufficient for all steps.  
- Do not reuse completed outputs (e.g., `output:assemble_unit` cannot be reused).  
- Final delivery requires all outputs in acceptance rules to be present.