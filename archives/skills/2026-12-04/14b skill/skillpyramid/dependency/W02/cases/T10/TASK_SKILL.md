# Product Delivery Sequential Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential product assembly and delivery when `output:treat_core` is pre-existing in starting_stock, requiring additional processing steps to meet delivery acceptance rules.  

## Possible Strategies  
Follow strict sequential dependencies:  
1. Confirm `output:treat_core` is available (from starting_stock).  
2. Execute `shape_joint` → `calibrate_bench` → `assemble_unit` → `tune_unit` → `package_unit` in order.  
3. Verify all delivery acceptance outputs (`package_unit`, `assemble_unit`, `tune_unit`, `treat_core`) are present.  
4. Submit via `deliver` tool.  

## Retrieved Lessons  
- **sequential-product-assembly-prerequisite-workflow**: Confirmed strict sequential dependencies between processing steps (e.g., `shape_joint` must precede `calibrate_bench`).  
- **dependency-w02-r08**: Validated that `output:treat_core` in starting_stock allows skipping core-forming steps but requires assembly/tuning/packaging.  
- **product-assembly-sequential-workflow**: Emphasized verification of intermediate outputs via `inspect` before proceeding.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm `output:treat_core` is present (from initial observation).  
2. **Shape Joint**: Run `shape_joint` (consumes 1 work unit) → check `output:shape_joint` via `inspect`.  
3. **Calibrate Bench**: Run `calibrate_bench` (1 work unit) → confirm `output:calibrate_bench` via `inspect`.  
4. **Assemble Unit**: Run `assemble_unit` (1 work unit) → confirm `output:assemble_unit` via `inspect`.  
5. **Tune Unit**: Run `tune_unit` (1 work unit) → confirm `output:tune_unit` via `inspect`.  
6. **Package Unit**: Run `package_unit` (1 work unit) → confirm `output:package_unit` via `inspect`.  
7. **Final Verification**: Ensure all delivery acceptance outputs (`package_unit`, `assemble_unit`, `tune_unit`, `treat_core`) are present.  
8. **Submit**: Use `deliver` tool to submit the product.  

## Cautions  
- Repeating any completed operation (e.g., re-running `shape_joint` after success) will permanently scrap the workpiece.  
- Delivery submission requires all outputs in the acceptance rule (`package_unit`, `assemble_unit`, `tune_unit`, `treat_core`).  
- Work units are limited (24 available, 5 consumed in this workflow). Avoid unnecessary steps.  

Current observations and environment feedback always override this skill.