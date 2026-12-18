# Produce Calibrated Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) by directly executing the `calibrate_bench` tool when the prerequisite `activated_joint` is already present in starting_stock, then submit the result.

## Possible Strategies
1. **Prerequisite Verification**: Confirm `activated_joint` exists in starting_stock via inspection.
2. **Direct Calibration**: Execute `calibrate_bench` to generate the required output, as no intermediate steps are needed.
3. **Submission**: Use `finish_work_order` to finalize the workpiece once the calibrated fixture is confirmed.

## Retrieved Lessons
- **direct-processing-with-prerequisite**: Execute tools directly when prerequisites are present in starting_stock.
- **dependency-w11-r07**: Product-acceptance workflows with pre-activated joints require shaping, calibration, and tuning, but this task only needs calibration.

## Execution Checklist
- **Confirm Prerequisite**: Use `inspect` to verify `activated_joint` is in `available_outputs` (already stated in starting_stock).  
- **Calibrate Fixture**: Execute `calibrate_bench` to produce `output:calibrate_bench` (requires 1 work unit).  
- **Verify Output**: Use `inspect` to confirm `output:calibrate_bench` is in `available_outputs` and track completed operations.  
- **Submit Result**: Call `finish_work_order` to submit the calibrated fixture and end the work order (costs 0 work units).  

## Cautions
- **Prerequisite Assumption**: Relies on `activated_joint` being guaranteed in starting_stock; if missing, this skill fails.  
- **No Intermediate Steps**: Assumes `calibrate_bench` does not require additional steps (e.g., `shape_joint` or `tune_unit`). If dependencies exist, this skill may fail.  
- **Resource Efficiency**: Uses 1 work unit and 1 call, leaving 23 work units and 31 calls for potential adjustments.  

Current observations and environment feedback always override this skill.