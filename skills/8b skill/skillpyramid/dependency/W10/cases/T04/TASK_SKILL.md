# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` by executing the `tune_unit` tool after ensuring the calibrated fixture (`output:calibrate_bench`) is available, leveraging direct tool execution when prerequisites are met.

## Possible Strategies
1. Verify `calibrate_bench` is available via direct execution (required prerequisite for `tune_unit`).  
2. Execute `tune_unit` to produce the target output.  
3. Submit the completed product using `finish_work_order`.

## Retrieved Lessons
- **Calibration Prerequisite**: `calibrate_bench` must precede `tune_unit` (from `dependency-w10-r16`).  
- **Direct Execution**: Use direct tool invocation for `tune_unit` when prerequisites are met (from `dependency-w10-r07`).  
- **Resource Management**: Ensure sufficient work_units (24 available) and calls (32 remaining) for sequential steps.

## Execution Checklist
1. **Check Calibrated Fixture Availability**:  
   - If `calibrate_bench` is not in `available_outputs`, run `calibrate_bench` to produce `output:calibrate_bench`.  
2. **Execute Tuning Station**:  
   - Run `tune_unit` to generate `output:tune_unit` (prerequisites: `calibrate_bench`, `activated_joint`, and `formed_core` from starting_stock).  
3. **Submit Output**:  
   - Use `finish_work_order` to finalize the work order once `output:tune_unit` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Dependency**: `calibrate_bench` is mandatory for `tune_unit`; omitting it will fail the tuning step.  
- **Resource Limits**: Ensure at least 1 work_unit remains after executing `tune_unit` (24 units available).  
- **Submission Tool**: Always use `finish_work_order` for submission, not `deliver`, as specified in the task context.  
- **No Redundant Steps**: Avoid re-executing tools after successful completion; this wastes calls and work_units.  

Current observations and environment feedback always override this skill.