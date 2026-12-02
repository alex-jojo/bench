# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Single-step processing to generate `output:form_core` when no prior operations are required.  

## Possible Strategies  
Directly execute the `form_core` tool since the starting stock contains no prior processing outputs, and the target explicitly requires `output:form_core`.  

## Retrieved Lessons  
- **dependency-w01-r02**: Confirms that `form_core` is required to produce `output:form_core` when it is absent from the starting stock.  
- **dependency-w01-r11**: Highlights the importance of verifying prerequisites, though no prior steps are needed here.  

## Execution Checklist  
1. Use `inspect` to confirm `available_outputs` is empty and `starting_stock` contains no prior processing.  
2. Execute `form_core` to produce `output:form_core` (costs 1 work unit and 1 call).  
3. Use `inspect` again to verify `output:form_core` is now in `available_outputs`.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Avoid using irrelevant tools like `treat_core` or `calibrate_bench`, as they do not contribute to `output:form_core`.  
- Ensure at least 1 work unit is available before executing `form_core`.  
- Repeating `form_core` after success will scrap the workpiece. Always confirm output availability before submission.  

Current observations and environment feedback always override this skill.