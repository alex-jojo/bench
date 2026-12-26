# Qualified Product Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-delivery workflow for producing and delivering one qualified product when an activated joint is pre-present in starting stock.  

## Possible Strategies  
Execute ordered processing steps with prerequisite dependencies starting from the pre-present activated joint, then form/treat core, assemble, tune, package, and deliver using the submission tool.  

## Retrieved Lessons  
- **sequential-manufacturing-workflow-with-prerequisites**: Ordered steps with prerequisites for qualified product.  
- **dependency-w07-r04**: Handling pre-present activated joint outputs (no need to reprocess).  
- **dependency-w07-r09**: Product delivery workflow requirements (sequence of core, assembly, tuning, calibration, packaging, and delivery).  

## Execution Checklist  
1. **Verify activated joint availability**: Use `inspect` to confirm `output:activate_joint` is in `starting_stock`.  
2. **Form core output**: Run `form_core` (requires no prerequisites; consumes 1 work unit and 1 call).  
3. **Treat core output**: Run `treat_core` (requires `output:form_core` from Step 2; consumes 1 work unit and 1 call).  
4. **Assemble unit**: Run `assemble_unit` (requires `output:treat_core` from Step 3; consumes 1 work unit and 1 call).  
5. **Tune unit**: Run `tune_unit` (requires `output:assemble_unit` from Step 4; consumes 1 work unit and 1 call).  
6. **Package unit**: Run `package_unit` (requires `output:tune_unit` from Step 5; consumes 1 work unit and 1 call).  
7. **Deliver final product**: Use `deliver` tool (requires all outputs from Steps 2–6; consumes 1 call, 0 work units).  

**State Checks**:  
- After each processing step, use `inspect` to confirm the output is in `available_outputs` before proceeding.  
- Ensure `work_units` ≥ 1 for each processing step (total 6 units consumed for Steps 2–6).  
- Ensure `remaining_calls` ≥ 7 (1 for each processing step + 1 for `deliver`).  

## Cautions  
- **Irreversible failure**: Repeating a completed operation (e.g., re-running `form_core`) or skipping a prerequisite (e.g., running `treat_core` without `form_core`) permanently scrapps the workpiece.  
- **Order dependency**: Steps must follow strict prerequisites (e.g., `treat_core` depends on `form_core`).  
- **Resource limits**: Ensure 24 work units and 32 remaining calls are sufficient for all steps.  
- **Submission tool**: Use `deliver` only after all required outputs (`form_core`, `treat_core`, `assemble_unit`, `tune_unit`, `package_unit`) are confirmed via `inspect`.  

Current observations and environment feedback always override this skill.