# Product-Vela Creation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Create a qualified product-vela by sequentially executing core formation, joint shaping/activation, unit assembly, tuning, packaging, and final submission.

## Possible Strategies
1. Execute core formation (`form_core`) and treatment (`treat_core`) to generate foundational components.
2. Shape and activate joints (`shape_joint`, `activate_joint`) for assembly readiness.
3. Assemble unit (`assemble_unit`) using prepared components.
4. Calibrate bench (`calibrate_bench`) to validate assembly alignment.
5. Tune unit (`tune_unit`) for functional optimization.
6. Package final product (`package_unit`) for delivery.
7. Submit completed product-vela via `finish_work_order`.

## Retrieved Lessons
- **Core Preparation**: Use `form_core` and `treat_core` to generate core components (dependency-w10-r06, direct-core-formation).
- **Joint Processing**: Sequence `shape_joint` before `assemble_unit` (dependency-w10-r06).
- **Calibration Requirement**: `calibrate_bench` must precede `tune_unit` (dependency-w10-r10).
- **Output Validation**: Confirm all required outputs are in `available_outputs` before submission (dependency-w10-r19).

## Execution Checklist
1. **Form Core**: Execute `form_core` to produce `output:form_core`.  
   - *Prerequisite*: `treat_core` must be in starting_stock (direct-core-formation).  
   - *Validation*: Confirm `output:form_core` in `available_outputs`.  

2. **Treat Core**: Execute `treat_core` to produce `output:treat_core`.  
   - *Prerequisite*: No additional steps required (direct-core-formation).  
   - *Validation*: Confirm `output:treat_core` in `available_outputs`.  

3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint`.  
   - *Prerequisite*: No additional steps required (execute-tool-directly).  
   - *Validation*: Confirm `output:shape_joint` in `available_outputs`.  

4. **Activate Joint**: Execute `activate_joint` to produce `output:activate_joint`.  
   - *Prerequisite*: No additional steps required (execute-tool-directly).  
   - *Validation*: Confirm `output:activate_joint` in `available_outputs`.  

5. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit`.  
   - *Prerequisite*: `output:shape_joint` and `output:activate_joint` must be present.  
   - *Validation*: Confirm `output:assemble_unit` in `available_outputs`.  

6. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.  
   - *Prerequisite*: No additional steps required (execute-tool-directly).  
   - *Validation*: Confirm `output:calibrate_bench` in `available_outputs`.  

7. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit`.  
   - *Prerequisite*: `output:calibrate_bench` must be present.  
   - *Validation*: Confirm `output:tune_unit` in `available_outputs`.  

8. **Package Unit**: Execute `package_unit` to produce `output:package_unit`.  
   - *Prerequisite*: No additional steps required (execute-tool-directly).  
   - *Validation*: Confirm `output:package_unit` in `available_outputs`.  

9. **Submit Product**: Use `finish_work_order` to submit product-vela for acceptance.  
   - *Prerequisite*: All outputs (`output:package_unit`, `output:assemble_unit`, etc.) must be present.  
   - *Validation*: Confirm `product-vela` meets acceptance criteria via `inspect`.  

## Cautions
- **Prerequisite Failures**: Missing outputs (e.g., `treat_core`) will scrap the workpiece.  
- **Resource Limits**: 24 work_units limit the number of operations; prioritize critical steps (core/joint processing).  
- **Submission Timing**: Use `finish_work_order` only after all required outputs are validated.  
- **Tool Order**: `calibrate_bench` must precede `tune_unit`; skip steps to avoid invalidation.