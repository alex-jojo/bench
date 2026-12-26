# Product-Vela Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential assembly of a qualified product-vela product by completing six mandatory processing steps and submitting via `finish_work_order`.  

## Possible Strategies  
Follow a dependency-respecting sequence:  
1. **Form and treat core components** (`form_core` → `treat_core`)  
2. **Shape and activate joints** (`activate_joint` → `shape_joint`)  
3. **Assemble unit** (`assemble_unit`)  
4. **Calibrate and tune** (`calibrate_bench` → `tune_unit`)  
5. **Package final product** (`package_unit`)  
6. **Submit via `finish_work_order`** after all outputs are present  

## Retrieved Lessons  
- **structured-product-assembly-delivery-workflow**: Confirms six mandatory steps are required for delivery acceptance.  
- **dependency-w09-r19**: Highlights that `product-vela` requires `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:assemble_unit`, and `output:shape_joint`.  
- **dependency-w09-r02**: Emphasizes `form_core` must be executed if `output:form_core` is not in starting_stock.  
- **dependency-w09-r03**: Shows `activate_joint` is required for joint-related outputs.  

## Execution Checklist  
1. **Form Core**: Execute `form_core` to generate `output:form_core` (required even if `treat_core` exists in starting_stock).  
2. **Treat Core**: Run `treat_core` to produce `output:treat_core` (ensures core treatment is completed).  
3. **Activate Joint**: Run `activate_joint` to generate `output:activate_joint` (prerequisite for `shape_joint`).  
4. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).  
5. **Assemble Unit**: Run `assemble_unit` to prepare the unit for calibration and tuning.  
6. **Calibrate Bench**: Complete `calibrate_bench` to ensure fixture readiness.  
7. **Tune Unit**: Execute `tune_unit` to finalize unit adjustments.  
8. **Package Unit**: Run `package_unit` to prepare the product for delivery.  
9. **Submit**: Use `finish_work_order` only after all required outputs (`form_core`, `treat_core`, `activate_joint`, `assemble_unit`, `shape_joint`, `package_unit`) are confirmed via `inspect`.  

## Cautions  
- Repeating any completed operation (e.g., re-running `form_core`) will scrap the workpiece.  
- `finish_work_order` must be used as the submission tool (not `deliver`) based on the current task context.  
- Ensure all six processing steps are completed before submission; missing steps will fail acceptance.  
- Work units are limited (24 available), so avoid redundant or unnecessary operations.  

Current observations and environment feedback always override this skill.