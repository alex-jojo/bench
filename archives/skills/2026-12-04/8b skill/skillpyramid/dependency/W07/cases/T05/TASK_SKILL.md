# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) by executing required processing steps using pre-existing treated core and activated joint from starting stock.

## Possible Strategies
1. Validate availability of `output:activate_joint` and `output:treat_core` via `inspect`.
2. Execute `shape_joint` to produce shaped joint (prerequisite for assembly).
3. Execute `assemble_unit` to combine components (prerequisite for calibration).
4. Execute `calibrate_bench` to produce final output.
5. Submit completed workpiece using `finish_work_order`.

## Retrieved Lessons
- **dependency-w07-r06**: Direct tool execution for calibrated fixture production requires sequential execution of `shape_joint`, `assemble_unit`, and `calibrate_bench`.
- **dependency-w07-r04**: Activated joint availability validation ensures `shape_joint` can proceed without reprocessing.
- **dependency-w07-r01**: Treated core validation confirms starting stock sufficiency for core-related steps.
- **dependency-w07-r19**: Prerequisite validation before operations prevents redundant processing and ensures workflow integrity.

## Execution Checklist
1. **Confirm prerequisites**:  
   - Run `inspect` to verify `output:activate_joint` and `output:treat_core` are in `available_outputs`.  
   - Ensure no missing dependencies for `shape_joint` or `assemble_unit`.  

2. **Execute shape_joint**:  
   - Call `shape_joint` to produce `output:shape_joint`.  
   - Validate `output:shape_joint` appears in `available_outputs` via `inspect`.  

3. **Execute assemble_unit**:  
   - Call `assemble_unit` to produce `output:assemble_unit`.  
   - Confirm `output:assemble_unit` is in `available_outputs` after execution.  

4. **Execute calibrate_bench**:  
   - Call `calibrate_bench` to produce `output:calibrate_bench`.  
   - Verify `output:calibrate_bench` is added to `available_outputs` via `inspect`.  

5. **Submit for acceptance**:  
   - Call `finish_work_order` with target `output:calibrate_bench` to finalize the work order.  

## Cautions
- **Avoid redundant processing**: Repeating completed operations (e.g., re-running `calibrate_bench`) permanently scraps the workpiece.  
- **Prerequisite dependency**: Omitting `assemble_unit` or `shape_joint` will fail to meet the target’s acceptance rule.  
- **Resource management**: Ensure sufficient work units (minimum 24) and remaining calls (minimum 32) for all steps.  
- **Order sensitivity**: Execute `shape_joint` before `assemble_unit`, and `assemble_unit` before `calibrate_bench` to satisfy sequential dependencies.  

Current observations and environment feedback always override this skill.