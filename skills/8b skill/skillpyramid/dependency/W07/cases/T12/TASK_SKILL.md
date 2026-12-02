# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) by executing the calibrate_bench tool after verifying all prerequisite outputs are available in the starting stock.

## Possible Strategies
1. Confirm the starting stock contains `form_core`, `shape_joint`, `activate_joint`, and `treat_core` via `inspect`.
2. Execute `assemble_unit` using `form_core` and `shape_joint` from starting stock.
3. Execute `calibrate_bench` using `assemble_unit` output and `treat_core` from starting stock.
4. Submit the completed workpiece using `finish_work_order`.

## Retrieved Lessons
- **dependency-w07-r06**: Calibrated fixture requires sequential execution of `shape_joint`, `assemble_unit`, and `calibrate_bench`. Starting stock provides `shape_joint`, so `assemble_unit` can proceed directly.
- **dependency-w07-r19**: Prerequisite validation via `inspect` is mandatory before executing each tool.
- **dependency-w07-r04**: `shape_joint` is already available in starting stock, eliminating the need for redundant processing.

## Execution Checklist
1. **Confirm Starting Stock**:  
   - Run `inspect` to verify `form_core`, `shape_joint`, `activate_joint`, and `treat_core` are in `available_outputs`.  
   - Ensure no missing prerequisites for `assemble_unit` or `calibrate_bench`.

2. **Execute Assemble Unit**:  
   - Run `assemble_unit` to produce `assemble_unit` output using `form_core` and `shape_joint` from starting stock.  
   - Validate `assemble_unit` appears in `available_outputs` via `inspect`.

3. **Execute Calibrate Bench**:  
   - Run `calibrate_bench` to produce `calibrate_bench` output using `assemble_unit` and `treat_core` from starting stock.  
   - Confirm `calibrate_bench` appears in `available_outputs` via `inspect`.

4. **Submit Work Order**:  
   - Use `finish_work_order` to submit the calibrated fixture output for acceptance.  
   - Ensure remaining calls > 0 before submission.

## Cautions
- **Single-Use Processing**: Repeating `assemble_unit` or `calibrate_bench` after completion scraps the workpiece.  
- **Prerequisite Checks**: Always validate inputs via `inspect` before executing tools.  
- **Resource Limits**: Monitor remaining calls and work units to avoid exceeding limits during execution.  
- **Order Dependency**: `calibrate_bench` requires `assemble_unit` output; omitting `assemble_unit` will fail acceptance.  
- **No Redundant Steps**: Starting stock provides required inputs; avoid unnecessary tool executions.  

Current observations and environment feedback always override this skill.