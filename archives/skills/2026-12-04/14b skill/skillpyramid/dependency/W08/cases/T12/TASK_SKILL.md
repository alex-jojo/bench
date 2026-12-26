# Calibrate Bench Directly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate the `output:calibrate_bench` calibrated fixture output as the sole target, with no prior dependencies required.  

## Possible Strategies  
Directly execute the `calibrate_bench` tool since the required output is not in starting_stock and no dependencies are listed for this tool. Verify output availability via inspection before submission.  

## Retrieved Lessons  
- **calibrate-bench**: Confirms `output:calibrate_bench` can be produced independently using the calibration station, with verification via `inspect`.  
- **dependency-w08-r20**: Highlights that submission via `finish_work_order` is valid when the target output is present in `available_outputs`.  

## Execution Checklist  
1. Use `inspect` to confirm `output:calibrate_bench` is not already present in `available_outputs`.  
2. Execute `calibrate_bench` to produce the required output.  
3. Use `inspect` again to verify `output:calibrate_bench` is available and no errors occurred.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Ensure `calibrate_bench` is not repeated after completion, as this will scrap the workpiece.  
- Confirm sufficient `work_units` (minimum 1) are available for calibration.  
- Do not assume hidden prerequisites for `calibrate_bench` unless explicitly stated in the environment feedback.  

Current observations and environment feedback always override this skill.