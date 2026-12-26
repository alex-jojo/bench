# Product-orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-orion by executing core formation, joint activation, assembly, calibration, core treatment, tuning, and packaging operations in sequence, ensuring all required outputs are available before submission.

## Possible Strategies
1. Execute core formation (`form_core`) directly from starting stock.
2. Treat the formed core using `treat_core` to ensure core readiness.
3. Shape and activate joints using `shape_joint` and `activate_joint` (if required by acceptance rules).
4. Assemble the unit using `assemble_unit` with treated core and other components.
5. Calibrate the bench using `calibrate_bench` to ensure precision.
6. Tune the unit using `tune_unit` for functional alignment.
7. Package the final product using `package_unit` for delivery.
8. Verify all outputs via `inspect` before submission.

## Retrieved Lessons
- **Direct Tool Execution**: Use `direct-tool-execution` for terminal operations when inputs are available (e.g., `form_core`, `treat_core`).  
- **Core Treatment Dependency**: `treat_core` must precede `assemble_unit` to ensure core readiness.  
- **Joint Activation**: `activate_joint` requires `shape_joint` output (confirmed via `inspect`).  
- **Terminal Packaging**: Use `package_unit` directly if no intermediate steps are needed (confirmed via `inspect`).  

## Execution Checklist
1. **Form Core**:  
   - Execute `form_core` directly (no prerequisites).  
   - Verify `output:form_core` via `inspect`.  

2. **Treat Core**:  
   - Execute `treat_core` using `form_core` as input.  
   - Verify `output:treat_core` via `inspect`.  

3. **Shape and Activate Joint**:  
   - Execute `shape_joint` (if `output:activate_joint` is not in starting stock).  
   - Execute `activate_joint` using `shape_joint` output.  
   - Verify `output:shape_joint` and `output:activate_joint` via `inspect`.  

4. **Assemble Unit**:  
   - Execute `assemble_unit` using `treat_core` and `activate_joint` as inputs.  
   - Verify `output:assemble_unit` via `inspect`.  

5. **Calibrate Bench**:  
   - Execute `calibrate_bench` directly (no prerequisites).  
   - Verify `output:calibrate_bench` via `inspect`.  

6. **Tune Unit**:  
   - Execute `tune_unit` using `assemble_unit` output.  
   - Verify `output:tune_unit` via `inspect`.  

7. **Package Unit**:  
   - Execute `package_unit` directly if no intermediate steps are needed.  
   - Verify `output:package_unit` via `inspect`.  

8. **Final Submission**:  
   - Use `finish_work_order` to submit the completed product-orion.  

## Cautions
- **Resource Management**: Monitor `work_units` (24 available) and `remaining_calls` (32) to avoid exhaustion.  
- **Prerequisite Checks**: Ensure all inputs (e.g., `treat_core`, `activate_joint`) are available before executing dependent tools.  
- **No Redundant Steps**: Avoid repeating operations or skipping critical steps like `treat_core` or `calibrate_bench`.  
- **Submission Tool**: Use `finish_work_order` for product-orion acceptance, not `deliver`.  

Current observations and environment feedback always override this skill.