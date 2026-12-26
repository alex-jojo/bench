# Product-Luma Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Sequential assembly of a product-luma product requiring strict prerequisite dependencies between processing steps.  

## Possible Strategies  
Follow the interdependent workflow:  
1. **Core Preparation**: Execute `form_core` to generate foundational outputs.  
2. **Joint Processing**: Complete `activate_joint` → `shape_joint` in sequence to prepare joints.  
3. **Fixture Calibration**: Run `calibrate_bench` to ensure assembly readiness.  
4. **Assembly**: Execute `assemble_unit` after all prerequisites are met.  
5. **Submission**: Use `finish_work_order` only after all required outputs are present in `available_outputs`.  

## Retrieved Lessons  
- **product-assembly-sequential-workflow**: Emphasizes strict prerequisite dependencies between processing steps.  
- **sequential-product-assembly-prerequisite-workflow**: Framework for sequential dependencies in product assembly.  
- **dependency-w02-r05**: Confirms the required sequence for product-luma includes `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit`.  

## Execution Checklist  
1. **Form Core**: Use `form_core` to produce `output:form_core`.  
   - Confirm via `inspect` that `output:form_core` is available.  
2. **Activate Joint**: Use `activate_joint` to produce `output:activate_joint`.  
   - Confirm via `inspect` that `output:activate_joint` is available.  
3. **Shape Joint**: Use `shape_joint` to produce `output:shape_joint`.  
   - Confirm via `inspect` that `output:shape_joint` is available.  
4. **Calibrate Bench**: Use `calibrate_bench` to produce `output:calibrate_bench`.  
   - Confirm via `inspect` that `output:calibrate_bench` is available.  
5. **Assemble Unit**: Use `assemble_unit` to produce `output:assemble_unit`.  
   - Confirm via `inspect` that `output:assemble_unit` is available.  
6. **Final Inspection**: Use `inspect` to verify all required outputs (`output:form_core`, `output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`, `output:assemble_unit`) are present.  
7. **Submit**: Use `finish_work_order` to submit the product-luma.  

## Cautions  
- **Strict Order**: Repeating or skipping steps (e.g., `shape_joint` before `activate_joint`) will scrap the workpiece.  
- **Resource Limits**: Each processing step consumes 1 work unit and 1 call. Ensure sufficient resources remain.  
- **Submission Timing**: Submit only after all required outputs are confirmed via `inspect`.  

Current observations and environment feedback always override this skill.