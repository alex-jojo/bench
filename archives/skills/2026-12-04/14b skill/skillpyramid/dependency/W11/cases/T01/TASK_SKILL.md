# Product-Orion Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly of a qualified product-orion product, ensuring all required outputs are explicitly generated and validated before submission.  

## Possible Strategies  
Sequence core formation and treatment, joint shaping, calibration, unit assembly, tuning, packaging, and submission while validating prerequisites at each step to meet product-orion requirements.  

## Retrieved Lessons  
- **validate-processing-prerequisites**: Verify required inputs for each processing step to avoid irreversible failures from missing dependencies or redundant operations.  
- **dependency-w11-r18**: Product-orion requires sequential processing of core, joints, and assembly, with explicit validation of all required outputs before submission.  
- **dependency-w11-r01**: Core treatment (`treat_core`) requires prior core formation (`form_core`) and validation that starting stock is unprocessed.  
- **dependency-w11-r07**: Product-orion assembly has specific sequence dependencies, including `shape_joint` → `calibrate_bench` → `tune_unit` → `finish_work_order`, assuming `output:activate_joint` is already present.  

## Execution Checklist  
1. **Validate starting stock**: Use `inspect` to confirm `starting_stock` has no prior processing.  
2. **Form core**: Execute `form_core` to produce `output:form_core`.  
3. **Treat core**: Execute `treat_core` to produce `output:treat_core` (requires `output:form_core`).  
4. **Shape joint**: Execute `shape_joint` to produce `output:shape_joint`.  
5. **Calibrate bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.  
6. **Assemble unit**: Execute `assemble_unit` to produce `output:assemble_unit` (requires `output:shape_joint` and `output:calibrate_bench`).  
7. **Tune unit**: Execute `tune_unit` to produce `output:tune_unit`.  
8. **Package unit**: Execute `package_unit` to produce `output:package_unit` (requires `output:assemble_unit` and `output:tune_unit`).  
9. **Final inspection**: Use `inspect` to confirm all required outputs (`form_core`, `treat_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.  
10. **Submit product**: Execute `finish_work_order` to submit the product-orion.  

## Cautions  
- Avoid repeating operations that have already been completed (e.g., re-running `form_core` after `output:form_core` exists will scrap the workpiece).  
- Ensure all prerequisites are explicitly validated before executing any processing step (e.g., `treat_core` requires `form_core`).  
- Use `inspect` at decision points to confirm `available_outputs` and remaining resources (e.g., `work_units`).  
- Maintain efficient use of `work_units` to avoid premature exhaustion during multi-step operations.  
- Follow exact sequence requirements for product-orion qualification (e.g., `package_unit` must follow `assemble_unit` and `tune_unit`).  

Current observations and environment feedback always override this skill.