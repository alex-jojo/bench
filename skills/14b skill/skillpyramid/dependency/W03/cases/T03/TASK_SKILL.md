# Form Core Output Skill  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-generation for `output:form_core` when starting stock contains no prior processing.  

## Possible Strategies  
Execute the core-forming station (`form_core`) directly to produce the required output, as no prerequisites are listed in the starting stock. Submission via `finish_work_order` confirms completion.  

## Retrieved Lessons  
- **dependency-w03-r02**: Confirmed that `form_core` produces `output:form_core` when the target is explicitly requested and no prior processing is present.  
- **dependency-w03-r03**: Submission via `finish_work_order` is the correct tool for local output targets like `output:form_core`.  

## Execution Checklist  
1. **Verify starting stock**: Confirm no prior processing exists (e.g., `output:treat_core` or `output:form_core` is absent).  
2. **Execute `form_core`**: Run the core-forming station to generate `output:form_core`.  
3. **Inspect**: Confirm `output:form_core` is in `available_outputs` and `episode_completed_operations` includes `form_core`.  
4. **Submit**: Use `finish_work_order` to complete the work order.  

## Cautions  
- Do not repeat `form_core`—it is single-use and will scrap the workpiece if attempted again.  
- Ensure sufficient work units (24 available) for processing.  
- Do not assume prerequisites like `output:treat_core` are required unless explicitly stated in the task.  

Current observations and environment feedback always override this skill.