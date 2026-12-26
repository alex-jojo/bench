# Direct Core Formation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct output production for `output:form_core` when no prerequisites are indicated in the starting stock  

## Possible Strategies  
Execute the core-forming station directly to produce the required output, leveraging the `direct-tool-execution` pattern established in retrieved skills.  

## Retrieved Lessons  
- **direct-tool-execution**: Confirms that tools like `form_core` can be executed directly when no prerequisites are required (e.g., empty starting stock).  
- **dependency-w01-r01**: Demonstrates direct execution for `treat_core` when no prior steps are needed, analogous to this task.  
- **dependency-w01-r11**: Validates that `form_core` can be triggered via direct execution after prerequisite validation (though none are required here).  

## Execution Checklist  
1. Confirm `form_core` is available in the action space (present in tools list).  
2. Execute `form_core` to generate `output:form_core`.  
3. Use `inspect` to verify `output:form_core` is in available_outputs.  
4. Submit via `finish_work_order` once the target output is confirmed.  

## Cautions  
- Ensure `form_core` is not repeated after successful execution (repeats scrap the workpiece).  
- Verify sufficient work units (24 available) for processing.  
- Do not assume prerequisites exist (none are required here, per starting_stock).  

Current observations and environment feedback always override this skill.