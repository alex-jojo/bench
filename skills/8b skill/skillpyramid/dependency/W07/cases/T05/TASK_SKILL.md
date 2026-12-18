# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) using the treated core and activated joint from starting stock, following sequential processing steps.

## Possible Strategies
1. **Form Core**: Convert the treated core into formed core using `form_core` (required for assembly).  
2. **Shape Joint**: Use the activated joint (already present) to produce shaped joint via `shape_joint`.  
3. **Assemble Unit**: Combine formed core and shaped joint into an assembled unit using `assemble_unit`.  
4. **Calibrate Bench**: Execute `calibrate_bench` on the assembled unit to produce the target output.  
5. **Submit**: Use `finish_work_order` to finalize the calibrated fixture output.  

## Retrieved Lessons
- **Dependency-w07-r15**: `calibrate_bench` requires prerequisites like formed core and assembled unit. Ensure all prior steps are completed before attempting calibration.  
- **Product-Delivery-Workflow**: Sequential execution (`form_core → shape_joint → assemble_unit → calibrate_bench`) is critical to meet acceptance rules. Skipping steps invalidates the output.  
- **Dependency-w07-r02**: Directly use `form_core` on treated core to avoid redundant processing.  

## Execution Checklist
1. **Confirm Inputs**:  
   - `output:treat_core` (already present in starting stock).  
   - `output:activate_joint` (already present in starting stock).  
2. **Form Core**:  
   - Execute `form_core` to produce `output:form_core`.  
3. **Shape Joint**:  
   - Execute `shape_joint` to produce `output:shape_joint` (uses `output:activate_joint`).  
4. **Assemble Unit**:  
   - Execute `assemble_unit` with `output:form_core` and `output:shape_joint`.  
5. **Calibrate Bench**:  
   - Execute `calibrate_bench` on the assembled unit (requires `output:assemble_unit`).  
6. **Finalize**:  
   - Use `finish_work_order` to submit `output:calibrate_bench` upon successful calibration.  

## Cautions
- **Prerequisite Failures**: If `calibrate_bench` fails due to missing prerequisites (e.g., incomplete assembly), recheck prior steps (`form_core`, `shape_joint`, `assemble_unit`).  
- **Resource Limits**: Ensure sufficient work units (minimum 24) for sequential processing.  
- **No Parallel Steps**: Strictly follow the order to avoid invalidating the acceptance rule.  
- **Submission Tool**: Only use `finish_work_order` after confirming `output:calibrate_bench` is available via inspection.  

Current observations and environment feedback always override this skill.