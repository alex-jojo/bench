# Calibrate Fixture with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Single-step production of the calibrated fixture output (`output:calibrate_bench`) with validation of prerequisites to prevent workpiece scrapping.  

## Possible Strategies  
1. Confirm the treated core output is present in starting_stock via inspection.  
2. Execute `calibrate_bench` directly since no additional prerequisites are required.  
3. Verify output availability and submit via `finish_work_order`.  

## Retrieved Lessons  
- **dependency-w02-r06**: Confirms prerequisite validation is critical for fixture calibration, even when starting_stock indicates readiness.  
- **process-with-prerequisite-validation**: Emphasizes explicit validation of inputs before executing any tool.  
- **validate-prerequisites**: Provides a general pattern to ensure no missing inputs for the target tool.  

## Execution Checklist  
1. **Inspect** to confirm `output:treat_core` is present in `available_outputs` (already indicated in starting_stock, but explicitly verify via inspection).  
2. **Execute `calibrate_bench`** (consumes 1 work unit and 1 call).  
3. **Inspect** again to confirm `output:calibrate_bench` is available in `available_outputs`.  
4. **Call `finish_work_order`** to submit the completed work order.  

## Cautions  
- Ensure no unlisted prerequisites exist for `calibrate_bench` beyond `output:treat_core`.  
- Repeating `calibrate_bench` after success will permanently scrap the workpiece.  
- Always verify output availability via inspection before submission.  

Current observations and environment feedback always override this skill.