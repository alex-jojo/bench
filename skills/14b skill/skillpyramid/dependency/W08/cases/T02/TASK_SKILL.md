# Form Core Output Directly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-processing-output: Generate `output:form_core` when starting stock has no prior processing.  

## Possible Strategies  
Directly invoke the `form_core` tool to produce the required output, as no prerequisites are indicated in the starting stock. Verify output availability via inspection and submit using `finish_work_order`.  

## Retrieved Lessons  
- **dependency-w08-r02**: Calibration (`calibrate_bench`) is only required if explicitly needed; avoid unnecessary steps.  
- **dependency-w08-r20**: If `output:form_core` is already present in starting stock, submission is sufficient. However, this case requires generation.  

## Execution Checklist  
1. Confirm `starting_stock` has no prior processing (as per task instruction).  
2. Run `form_core` to produce `output:form_core` (costs 1 work unit).  
3. Use `inspect` to verify `output:form_core` is in `available_outputs`.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Do not assume prerequisites like `calibrate_bench` or `treat_core` unless explicitly required by the task.  
- Ensure sufficient work units (minimum 1) are available before executing `form_core`.  
- Repeating `form_core` after completion will scrap the workpiece.  

Current observations and environment feedback always override this skill.