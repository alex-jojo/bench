# Core Formation Execution for Unprocessed Stock  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Produce `output:form_core` when the starting stock contains no prior processing outputs, ensuring compliance with task requirements and validation rules.  

## Possible Strategies  
1. Validate starting stock status using shared prerequisite validation logic.  
2. Directly execute `form_core` if no prerequisites are required.  
3. Confirm output availability via inspection before submission.  

## Retrieved Lessons  
- **core-formation-prerequisite-validation**: Confirms need to check starting_stock status even when explicitly stated as unprocessed.  
- **dependency-w05-r02**: Demonstrates form_core execution pattern when starting stock lacks prior processing.  
- **dependency-w05-r19**: Highlights risks of assuming unprocessed stock is sufficient without explicit validation.  

## Execution Checklist  
1. **Inspect** the workpiece to confirm `available_outputs` is empty (no prior processing).  
2. **Validate prerequisites** using `core-formation-prerequisite-validation` to confirm no hidden dependencies exist.  
3. **Execute `form_core`** if validation succeeds (no prerequisites required).  
4. **Inspect** again to verify `output:form_core` is present in `available_outputs`.  
5. **Submit** via `finish_work_order` once the target output is confirmed.  

## Cautions  
- Assume no hidden prerequisites exist only if `core-formation-prerequisite-validation` explicitly confirms this.  
- Repeating `form_core` after failure will scrap the workpiece (per rules).  
- Ensure `form_core` is explicitly present in the current `action_space` before execution.  

Current observations and environment feedback always override this skill.