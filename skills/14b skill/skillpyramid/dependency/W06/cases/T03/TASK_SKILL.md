# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Core-processing task to generate `output:form_core` when starting stock has no prior processing.  

## Possible Strategies  
Directly execute `form_core` as the primary step when starting stock lacks prior processing, then verify output availability via `inspect` before submission.  

## Retrieved Lessons  
- **dependency-w06-r02**: Confirms that `form_core` is required to generate `output:form_core` when starting stock has no prior processing.  
- **dependency-w06-r01**: Highlights the importance of verifying core-related outputs via `inspect` to ensure they meet acceptance rules.  

## Execution Checklist  
1. Use `inspect` to confirm starting stock has no prior processing (e.g., no `output:form_core` or other intermediate outputs).  
2. Execute `form_core` to generate the required `output:form_core` (costs 1 work unit).  
3. Use `inspect` again to verify `output:form_core` is present in `available_outputs`.  
4. Submit via `finish_work_order` once the target output is confirmed.  

## Cautions  
- Repeating `form_core` after successful execution will scrap the workpiece.  
- Ensure sufficient work units (currently 24 available) before executing `form_core`.  
- Always use `inspect` to confirm output availability before submission to avoid incomplete work orders.  

Current observations and environment feedback always override this skill.