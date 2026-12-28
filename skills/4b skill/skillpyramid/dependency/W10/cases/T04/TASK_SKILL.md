# Tune Unit Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by completing necessary preprocessing steps (joint shaping, fixture calibration) and executing the tuning station.

## Possible Strategies
1. Run `shape_joint` to generate the shaped joint (required for `tune_unit`).  
2. Run `calibrate_bench` to ensure fixture readiness (required for `tune_unit`).  
3. Execute `tune_unit` to finalize adjustments.  
4. Submit via `finish_work_order` once all prerequisites are met.  

## Retrieved Lessons
- **product-production-workflow-framework**: Confirms sequential dependencies (shape_joint → calibrate_bench → tune_unit).  
- **dependency-w10-r08**: Validates that shaping and calibration are critical prerequisites for tuning.  
- **dependency-w10-r07**: Rules out omitting `calibrate_bench` as it is explicitly required for `tune_unit`.  

## Execution Checklist
1. **Check inputs**:  
   - `output:activate_joint` (already present in starting stock).  
   - `output:treat_core` (already present in starting stock).  
   - `output:form_core` (already present in starting stock).  
2. **Run `shape_joint`**:  
   - Produces `output:shape_joint` (required for `tune_unit`).  
3. **Run `calibrate_bench`**:  
   - Produces `output:calibrate_bench` (required for `tune_unit`).  
4. **Run `tune_unit`**:  
   - Produces `output:tune_unit` (target output).  
5. **Submit via `finish_work_order`**:  
   - Confirms completion and ends the work order.  

## Cautions
- **Missing prerequisites**: If `shape_joint` or `calibrate_bench` are skipped, `tune_unit` cannot be executed.  
- **Work unit constraints**: Ensure sufficient work units are available for all steps.  
- **Order dependency**: `shape_joint` and `calibrate_bench` must precede `tune_unit`.  
- **Submission**: Only use `finish_work_order` when all required outputs (`output:tune_unit`) are validated.  

Current observations and environment feedback always override this skill.