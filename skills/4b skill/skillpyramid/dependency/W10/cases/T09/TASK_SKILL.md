# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level abstraction of standardized product manufacturing through sequential processing stages, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.

## Possible Strategies
Follow dependent tool-use sequences to generate required outputs, ensuring all acceptance criteria are met before submission. Execute core processing (form_core, treat_core), joint processing (shape_joint, activate_joint), assembly (assemble_unit), calibration (calibrate_bench), tuning (tune_unit), packaging (package_unit), and final delivery (deliver) in order.

## Retrieved Lessons
- **product-production-workflow-framework**: Dependent tool sequences for core/treatment, joint/activation, assembly, calibration, tuning, and packaging.
- **dependency-w10-r09**: Required outputs (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) and starting stock (activate_joint, treat_core).
- **dependency-w10-r02**: Core processing (form_core) is required when treat_core is present.

## Execution Checklist
1. **Form Core**: Run `form_core` to generate `output:form_core` (requires `output:treat_core` from starting stock).  
2. **Shape Joint**: Run `shape_joint` to generate `output:shape_joint` (pre-existing `output:activate_joint` may be used).  
3. **Assemble Unit**: Run `assemble_unit` to combine core and joint into a unit.  
4. **Calibrate Bench**: Run `calibrate_bench` to ensure fixture readiness.  
5. **Tune Unit**: Run `tune_unit` to finalize adjustments.  
6. **Package Unit**: Run `package_unit` to prepare for delivery.  
7. **Inspect**: Verify all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.  
8. **Deliver**: Submit via `deliver` only when all acceptance rule outputs are validated.  

## Cautions
- Ensure no prerequisites (e.g., untreated core, unshaped joint) are missing.  
- Manage work units efficiently; repeating operations scraps the workpiece.  
- Avoid reordering steps that invalidate dependencies (e.g., calibrating before forming).  
- Use `inspect` to confirm outputs and operations before submission.  
- Submit via `deliver` only when all acceptance rule outputs are met.  
Current observations and environment feedback always override this skill.