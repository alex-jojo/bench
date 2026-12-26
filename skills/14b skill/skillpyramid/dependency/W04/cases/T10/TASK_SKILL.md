# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product manufacturing and delivery when the treated core is already present but other processing steps (joint activation, assembly, tuning, packaging) are incomplete.  

## Possible Strategies  
1. Confirm available outputs via inspection.  
2. Execute missing core/joint processing steps (if required).  
3. Assemble, tune, and package the product unit.  
4. Deliver the final product using the `deliver` tool.  

## Retrieved Lessons  
- **product-assembly-workflow**: Core/joint processing, assembly, tuning, packaging, and delivery must follow sequential dependencies.  
- **dependency-w04-r10**: When the treated core is already present, activate_joint and shape_joint are required prerequisites for assembly.  
- **dependency-w04-r08**: Delivery requires all outputs: `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, and `package_unit`.  

## Execution Checklist  
1. **Inspect** to confirm available outputs and completed operations (e.g., `treat_core` is already present).  
2. **Run `activate_joint`** to produce `output:activate_joint` (required for assembly).  
3. **Run `shape_joint`** to produce `output:shape_joint` (required for assembly).  
4. **Run `assemble_unit`** to combine processed components (requires `output:activate_joint` and `output:shape_joint`).  
5. **Run `tune_unit`** to finalize unit specifications (requires `output:assemble_unit`).  
6. **Run `package_unit`** to prepare for delivery (requires `output:tune_unit`).  
7. **Submit via `deliver`** when all required outputs are present (`output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`).  

## Cautions  
- Processing steps are single-use; repeating operations will permanently scrap the workpiece.  
- Verify through inspection which steps have already been completed (e.g., `treat_core` is already present).  
- Work units are limited (24 available); each processing step consumes 1 unit.  
- Delivery requires all acceptance rule outputs to be present.  

Current observations and environment feedback always override this skill.