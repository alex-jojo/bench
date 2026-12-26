# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` by completing required processing steps, leveraging pre-existing starting stock components.

## Possible Strategies
1. Execute `calibrate_bench` to produce `output:calibrate_bench` (required prerequisite for `tune_unit`).  
2. Run `tune_unit` to generate the target output `output:tune_unit` using available inputs.  
3. Submit the completed work order via `finish_work_order`.

## Retrieved Lessons
- **Sequential Processing**: From `sequential-processing-for-product-delivery`, the workflow includes `calibrate_bench` before `tune_unit`.  
- **Prerequisite Validation**: From `dependency-w05-r17`, `tune_unit` requires `form_core`, `shape_joint`, `assemble_unit`, and `treat_core` (all present in starting stock).  
- **Submission Tool**: Use `finish_work_order` instead of `deliver` since the target is a local order, not full delivery.

## Execution Checklist
1. **Verify Prerequisites**:  
   - Confirm `output:calibrate_bench` is not yet completed via `inspect`.  
2. **Calibration**:  
   - Execute `calibrate_bench` (costs 1 call, 0 work units).  
3. **Tuning**:  
   - Run `tune_unit` (costs 1 call, 0 work units) after `calibrate_bench` completes.  
4. **Submission**:  
   - Use `finish_work_order` to submit the workpiece once `output:tune_unit` is available.  

## Cautions
- **Missing Calibration**: Skipping `calibrate_bench` will fail `tune_unit` due to missing prerequisites.  
- **Resource Limits**: Ensure sufficient calls (32 remaining) and work units (24 available) for sequential steps.  
- **No Repeats**: Avoid reusing completed operations (e.g., `tune_unit` after success).  

Current observations and environment feedback always override this skill.