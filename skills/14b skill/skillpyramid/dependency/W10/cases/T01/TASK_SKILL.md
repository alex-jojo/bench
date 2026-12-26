# Product-Vela Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing a qualified product-vela by sequentially executing core and joint processing steps with strict dependency validation.  

## Possible Strategies  
Execute core-forming → core-treatment → joint-shaping → joint-activation → calibration → assembly → tuning → packaging in sequence, ensuring all intermediate outputs are validated before proceeding.  

## Retrieved Lessons  
- **dependency-w10-r19**: Core-forming (`form_core`) and joint-activation (`activate_joint`) are prerequisites for assembly. Submission failed when `calibrate_bench` was missing, indicating it is required for final acceptance.  
- **manufacturing-sequential-dependency-workflow**: Strict sequence enforcement is critical. Reordering independent steps (e.g., `calibrate_bench` before `shape_joint`) is allowed but unnecessary if dependencies are already satisfied.  

## Execution Checklist  
1. **Form Core**: Run `form_core` to produce `output:form_core` (required for subsequent treatment).  
2. **Treat Core**: Run `treat_core` using `output:form_core` to produce `output:treat_core`.  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (prerequisite for assembly).  
4. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
5. **Calibrate Fixture**: Run `calibrate_bench` to produce `output:calibrate_bench` (required for final submission).  
6. **Assemble Unit**: Run `assemble_unit` using `output:shape_joint` and `output:activate_joint` to produce `output:assemble_unit`.  
7. **Tune Unit**: Run `tune_unit` to produce `output:tune_unit`.  
8. **Package Unit**: Run `package_unit` to produce `output:package_unit`.  
9. **Submit**: Use `finish_work_order` only when all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`) are present in `available_outputs`.  

## Cautions  
- Repeating any operation (e.g., `form_core` or `treat_core`) will permanently scrap the workpiece.  
- `calibrate_bench` must be completed before submission, as its absence caused a prior rejection.  
- Work units are consumed with each processing step; ensure sufficient resources (24 units available) to complete all operations.  
- If `inspect` reveals missing prerequisites (e.g., `output:shape_joint`), halt and resolve before proceeding.  

Current observations and environment feedback always override this skill.