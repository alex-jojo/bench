# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Core Formation: Generate the `output:form_core` by executing the core-forming station as a standalone atomic operation.  

## Possible Strategies  
Directly execute the `form_core` tool since the starting stock contains no prior processing. Submission is required via `finish_work_order` once the output is confirmed.  

## Retrieved Lessons  
- **form-core-output**: Directly maps to core-forming station execution.  
- **dependency-w06-r11**: Ensures `output:form_core` is generated if missing, though not required here due to starting_stock.  

## Execution Checklist  
1. Confirm `starting_stock` contains no prior operations (observed: "No listed processing operation has been performed").  
2. Execute the `form_core` tool at the core-forming station (consumes 1 work unit).  
3. Use `inspect` to verify `output:form_core` is available in `available_outputs`.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Repeating `form_core` after success will scrap the workpiece.  
- Ensure at least 1 work unit is available (24 confirmed in resources).  
- Do not assume prerequisites beyond starting_stock; no inputs are required for `form_core` in this context.  

Current observations and environment feedback always override this skill.