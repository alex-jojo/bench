# Product-Vela Core Assembly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble a qualified `product-vela` by completing all required processing steps in a dependency-compliant sequence.  

## Possible Strategies  
1. Start with core formation using `form_core` (as `output:form_core` is absent from starting stock).  
2. Proceed to core treatment with `treat_core`.  
3. Execute joint shaping (`shape_joint`) and activation (`activate_joint`).  
4. Assemble the unit via `assemble_unit`.  
5. Verify all required outputs via `inspect` before submission.  
6. Submit using `finish_work_order` only when all acceptance rule outputs are confirmed.  

## Retrieved Lessons  
- **form-core-output**: Core formation (`form_core`) is foundational and must be executed first if not present in starting stock.  
- **dependency-w06-r19**: Assembly (`assemble_unit`) depends on prior completion of `output:form_core` and `output:treat_core`.  
- **dependency-w06-r10**: All seven intermediate outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `package_unit`) must be completed for delivery.  
- **dependency-w06-r20**: Premature submission without verifying all outputs will fail acceptance.  

## Execution Checklist  
1. **Form Core**: Execute `form_core` (consumes 1 work unit) to produce `output:form_core`.  
2. **Treat Core**: Execute `treat_core` (consumes 1 work unit) to produce `output:treat_core`.  
3. **Shape Joint**: Execute `shape_joint` (consumes 1 work unit) to produce `output:shape_joint`.  
4. **Activate Joint**: Execute `activate_joint` (consumes 1 work unit) to produce `output:activate_joint`.  
5. **Calibrate Bench**: Execute `calibrate_bench` (consumes 1 work unit) to produce `output:calibrate_bench`.  
6. **Assemble Unit**: Execute `assemble_unit` (consumes 1 work unit) to produce `output:assemble_unit`.  
7. **Package Unit**: Execute `package_unit` (consumes 1 work unit) to produce `output:package_unit`.  
8. **Verify Outputs**: Use `inspect` to confirm all required outputs (`output:form_core`, `output:treat_core`, `output:shape_joint`, `output:activate_joint`, `output:calibrate_bench`, `output:assemble_unit`, `output:package_unit`) are present.  
9. **Submit**: Use `finish_work_order` to submit the product-vela only when all outputs are verified.  

## Cautions  
- **Single-Use Operations**: Repeating any processing step (e.g., re-running `form_core`) after completion will permanently scrap the workpiece.  
- **Resource Constraints**: Ensure sufficient `work_units` (minimum 7 units required for this sequence) before initiating steps.  
- **Order Dependency**: While independent operations are permissible, all outputs must be completed before submission.  
- **Verification First**: Always use `inspect` to confirm outputs are available before attempting submission.  

Current observations and environment feedback always override this skill.