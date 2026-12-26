# Product Delivery Sequential Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery task requiring ordered execution of interdependent processing steps to produce and submit a qualified product.  

## Possible Strategies  
Execute core formation, joint shaping, assembly, calibration, tuning, packaging, and delivery in sequence while respecting prerequisite dependencies and resource constraints.  

## Retrieved Lessons  
- **dependency-w10-r06**: Core and joint processing sequence requirements (e.g., `shape_joint` must precede `assemble_unit`).  
- **manufacturing-workflow-sequential-processing**: Ordered execution patterns (e.g., calibration must precede final submission).  
- **dependency-w10-r09**: Delivery sequence validation (e.g., `calibrate_bench` is required before submission).  
- **manufacturing-sequential-dependency-workflow**: Resource-constrained sequencing (e.g., avoid redundant operations to conserve work units).  

## Execution Checklist  
1. **Form Core**: Use `form_core` to generate `output:form_core` (required for assembly).  
2. **Treat Core**: Use `treat_core` to generate `output:treat_core` (if required by acceptance rules).  
3. **Shape Joint**: Use `shape_joint` to generate `output:shape_joint` (required before assembly).  
4. **Activate Joint**: Use `activate_joint` to generate `output:activate_joint` (if required by acceptance rules).  
5. **Assemble Unit**: Use `assemble_unit` to generate `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).  
6. **Calibrate Bench**: Use `calibrate_bench` to generate `output:calibrate_bench` (required before final submission).  
7. **Tune Unit**: Use `tune_unit` to generate `output:tune_unit` (if required by acceptance rules).  
8. **Package Unit**: Use `package_unit` to generate `output:package_unit` (if required by acceptance rules).  
9. **Deliver**: Submit via `deliver` only when all required outputs are present in `available_outputs`.  

## Cautions  
- Strict order dependency between core/joint processing and assembly (e.g., reordering may scrap the workpiece).  
- Single-use operations risk scrapping the workpiece on failure (e.g., repeating `form_core` after success).  
- Limited work units require efficient call allocation (e.g., avoid redundant steps like reusing `treat_core` if already present).  

Current observations and environment feedback always override this skill.