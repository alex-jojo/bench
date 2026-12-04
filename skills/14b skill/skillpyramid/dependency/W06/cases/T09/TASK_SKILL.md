# Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing/product delivery: Ensure all required processing steps are completed in sequence to meet delivery acceptance rules.  

## Possible Strategies  
Execute core formation and treatment first, followed by joint shaping and activation, then calibration, assembly, tuning, packaging, and final delivery using the most efficient sequence of operations.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Composing core treatment, joint activation, calibration, assembly, tuning, and packaging into a unified delivery schema.  
- **dependency-w06-r10**: Delivering qualified products through processing sequences starting from unprocessed stock.  
- **dependency-w06-r19**: Handling product assembly from unprocessed starting stock by ensuring all required outputs (e.g., `form_core`, `shape_joint`, `assemble_unit`) are completed before submission.  

## Execution Checklist  
1. **Form Core**: Use `form_core` to produce `output:form_core` (requires no prior steps).  
2. **Treat Core**: Use `treat_core` to produce `output:treat_core` (requires `output:form_core`).  
3. **Activate Joint**: Use `activate_joint` to produce `output:activate_joint` (requires no prior steps).  
4. **Shape Joint**: Use `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).  
5. **Calibrate Bench**: Use `calibrate_bench` to produce `output:calibrate_bench` (independent, but recommended before assembly).  
6. **Assemble Unit**: Use `assemble_unit` to produce `output:assemble_unit` (requires `output:form_core`, `output:treat_core`, `output:shape_joint`, `output:calibrate_bench`).  
7. **Tune Unit**: Use `tune_unit` to produce `output:tune_unit` (requires `output:assemble_unit`).  
8. **Package Unit**: Use `package_unit` to produce `output:package_unit` (requires `output:tune_unit`).  
9. **Deliver**: Use `deliver` tool (requires all outputs from steps 1–8).  

## Cautions  
- Must strictly follow processing dependencies to avoid scrapping the workpiece.  
- Limited work units (24) require efficient operation sequencing (8 steps × 1 work unit = 8 units used).  
- Delivery can only occur after all required outputs (`form_core`, `treat_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are completed.  
- Reusing outputs (e.g., `output:activate_joint` from starting_stock) is allowed if valid, but verify dependencies before skipping steps.  

Current observations and environment feedback always override this skill.