# Product Delivery Sequence with Pre-Existing Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product when the treated core is already present in starting stock, following a sequential processing workflow to meet delivery acceptance criteria.

## Possible Strategies
1. **Activate Joint**: Use `activate_joint` to generate `output:activate_joint` (required for `shape_joint`).  
2. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).  
3. **Form Core**: Execute `form_core` to generate `output:form_core` (requires `output:treat_core` from starting stock).  
4. **Assemble Unit**: Apply `assemble_unit` to create `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).  
5. **Calibrate Bench**: Use `calibrate_bench` to produce `output:calibrate_bench` (required for `tune_unit`).  
6. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`).  
7. **Package Unit**: Run `package_unit` to create `output:package_unit` (requires all prior outputs).  
8. **Deliver**: Submit via `deliver` to complete the product delivery task (requires all outputs in the sequence).  

## Retrieved Lessons
- **Sequential Processing**: Leverage the pre-existing `treat_core` to skip redundant steps (e.g., `form_core` is required for `assemble_unit`).  
- **Prerequisite Checks**: Ensure `activate_joint` is completed before `shape_joint` to avoid missing inputs.  
- **Critical Output**: `package_unit` is explicitly required for delivery (as noted in `dependency-w05-r20`).  

## Execution Checklist
1. **Verify Treated Core**: Confirm `output:treat_core` is available from starting stock.  
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`.  
3. **Shape Joint**: Execute `shape_joint` using `output:activate_joint`.  
4. **Form Core**: Run `form_core` using `output:treat_core`.  
5. **Assemble Unit**: Apply `assemble_unit` with `output:form_core` and `output:shape_joint`.  
6. **Calibrate Bench**: Use `calibrate_bench` to generate `output:calibrate_bench`.  
7. **Tune Unit**: Execute `tune_unit` with `output:assemble_unit` and `output:calibrate_bench`.  
8. **Package Unit**: Run `package_unit` to complete all required outputs.  
9. **Deliver**: Submit via `deliver` after confirming all outputs are available.  

## Cautions
- **Prerequisite Failures**: Skipping `activate_joint` or `form_core` will prevent subsequent steps.  
- **Work Unit Limits**: Monitor remaining work units (initially 24) to avoid failed processing.  
- **Call Limits**: Complete all steps within 32 remaining calls.  
- **Redundant Steps**: Repeating any operation (e.g., `shape_joint`) will scrap the workpiece.  
- **Missing Outputs**: Ensure `package_unit` is executed to avoid delivery rejection.  

Current observations and environment feedback always override this skill.