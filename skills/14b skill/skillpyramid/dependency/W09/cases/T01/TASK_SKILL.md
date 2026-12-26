# Product-Vela Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified product-vela product by executing ordered processing steps, validating intermediate outputs, and ensuring all acceptance criteria are met.  

## Possible Strategies  
Follow a sequential workflow to generate required outputs: form and treat the core, shape and activate joints, assemble the unit, tune and package the final product, then validate and submit. Reuse outputs where possible and avoid redundant operations.  

## Retrieved Lessons  
- **sequential-prerequisite-fulfillment-for-product-assembly**: Manufacturing workflows require ordered output generation (e.g., core treatment → assembly → calibration → packaging).  
- **dependency-w09-r06**: For product-vela, `output:shape_joint` and `output:calibrate_bench` may suffice if `output:activate_joint` is already present, but this depends on starting_stock.  
- **dependency-w09-r19**: Product-vela likely requires `form_core`, `treat_core`, `assemble_unit`, and one additional output (e.g., `package_unit` or `tune_unit`).  

## Execution Checklist  
1. **Form and Treat Core**  
   - Execute `form_core` (requires no inputs, produces `output:form_core`).  
   - Execute `treat_core` (requires `output:form_core`, produces `output:treat_core`).  

2. **Shape and Activate Joints**  
   - Execute `shape_joint` (requires no inputs, produces `output:shape_joint`).  
   - Execute `activate_joint` (requires `output:shape_joint`, produces `output:activate_joint`).  

3. **Assemble Base Unit**  
   - Execute `assemble_unit` (requires `output:treat_core` and `output:activate_joint`, produces `output:assemble_unit`).  

4. **Tune and Package**  
   - Execute `tune_unit` (requires `output:assemble_unit`, produces `output:tune_unit`).  
   - Execute `package_unit` (requires `output:tune_unit`, produces `output:package_unit`).  

5. **Validate Outputs**  
   - Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.  

6. **Submit Product**  
   - Use `finish_work_order` to submit the product-vela once all outputs are validated.  

## Cautions  
- **Strict Order**: Repeating or skipping steps may scrap the workpiece. For example, re-running `form_core` after it has been completed is invalid.  
- **Resource Limits**: Each processing step consumes 1 work unit (24 available). Avoid unnecessary steps to preserve resources.  
- **Validation First**: Always inspect after critical steps (e.g., after `assemble_unit`) to confirm outputs are available before proceeding.  
- **Ambiguous Acceptance Rules**: The exact acceptance criteria for `product-vela` are not explicitly defined. If submission fails, consider adding untested steps like `calibrate_bench` or `deliver` as alternatives.  

Current observations and environment feedback always override this skill.