# Product-Luma Assembly Workflow with Sequential Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Enforces sequential processing with explicit input-output dependencies for product-luma assembly, ensuring all prerequisites are validated before proceeding to subsequent steps.

## Possible Strategies
Execute core formation and treatment, joint shaping and activation, unit assembly, tuning, and packaging in sequential dependency order using validated prerequisites. The workflow follows the established sequence: `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`.

## Retrieved Lessons
- **Dependency Validation**: Leverage the `sequential-prerequisite-validation` framework to enforce strict order and input-output dependencies.
- **Prerequisite Check**: Confirm `treat_core` is not required here since it is not present in the starting stock (contrary to some skills, this workflow assumes it is omitted for this task).
- **Resource Management**: Track work unit consumption per operation (5 units total) and ensure remaining calls (32) are sufficient for the sequence.

## Execution Checklist
1. **Form Core**: Run `form_core` to produce `output:form_core` (consumes 1 work unit).  
   - Verify `output:form_core` appears in `available_outputs` via `inspect`.  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint` (consumes 1 work unit).  
   - Confirm `output:activate_joint` is available.  
3. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (consumes 1 work unit).  
   - Validate `output:shape_joint` is present.  
4. **Calibrate Bench**: Run `calibrate_bench` to produce `output:calibrate_bench` (consumes 1 work unit).  
   - Ensure `output:calibrate_bench` is available.  
5. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` (consumes 1 work unit).  
   - Confirm `output:assemble_unit` is in `available_outputs`.  
6. **Submit Product**: Use `finish_work_order` to submit the completed product-luma (no work units consumed).  
   - Verify all required outputs are present before submission.  

## Cautions
- **Strict Order Enforcement**: Rearranging steps (e.g., assembling before calibrating) causes prerequisite failures.  
- **Missing Prerequisites**: Omitting any step (e.g., skipping `calibrate_bench`) results in rejection.  
- **Resource Limits**: Ensure remaining work units (24) are sufficient for the 5 operations (5 units used).  
- **Dynamic Dependencies**: The acceptance rule for product-luma may require additional outputs beyond the sequence.  
- **Premature Submission**: Submitting without all outputs (e.g., missing `assemble_unit`) results in rejection.  

Current observations and environment feedback always override this skill.