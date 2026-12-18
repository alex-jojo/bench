# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by executing required calibration and tuning steps when `treated_core` and `formed_core` are present in starting_stock.

## Possible Strategies
1. Ensure `calibrate_bench` is executed before `tune_unit` (prerequisite per dependency-w10-r16).
2. Directly execute `tune_unit` once prerequisites are met.
3. Submit via `finish_work_order` after successful tuning.

## Retrieved Lessons
- **Calibration Prerequisite**: `calibrate_bench` must precede `tune_unit` (dependency-w10-r16).
- **Direct Execution**: Use `execute-tool-directly` for required steps when inputs are pre-present (direct-core-formation).
- **Submission**: Use `finish_work_order` for final submission (dependency-w10-r07).

## Execution Checklist
1. **Check Calibration**: Verify `calibrate_bench` is in `available_outputs` via `inspect`.  
   - If missing, run `calibrate_bench` (cost: 1 call, 1 work unit).  
2. **Execute Tuning**: Run `tune_unit` (cost: 1 call, 1 work unit).  
3. **Submit**: Use `finish_work_order` to complete the work order.  

## Cautions
- **Prerequisite Dependency**: `calibrate_bench` is mandatory for `tune_unit` success.  
- **Resource Limits**: Ensure sufficient work units (24 available) for calibration and tuning.  
- **No Redundant Steps**: Avoid unnecessary operations like `assemble_unit` or `shape_joint` unless required by other rules.  
- **Submission Tool**: Always use `finish_work_order` for final submission, not `deliver`.  

Current observations and environment feedback always override this skill.