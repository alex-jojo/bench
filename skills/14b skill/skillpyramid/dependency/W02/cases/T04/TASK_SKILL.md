# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
SINGLE-OUTPUT_MANUFACTURING: Generate the `output:form_core` when no prior processing exists on the supplied stock.  

## Possible Strategies  
Directly execute the `form_core` tool if the starting stock contains no prior processing. Confirm output availability via `inspect` before submission using `finish_work_order`.  

## Retrieved Lessons  
- **dependency-w02-r02**: Confirms `form_core` must be executed explicitly when `output:form_core` is not pre-existing in starting stock.  
- **dependency-w02-r01**: Highlights that core-related processing (e.g., `treat_core`) may depend on implicit prerequisites, but `form_core` itself requires no prior steps in this case.  

## Execution Checklist  
1. Use `inspect` to confirm `starting_stock` contains no prior processing (e.g., no `output:form_core` or other intermediate outputs).  
2. Execute `form_core` to generate the required `output:form_core` (consumes 1 work unit).  
3. Use `inspect` again to verify `output:form_core` is available in `available_outputs`.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Do not assume prerequisites exist; starting_stock explicitly states no prior processing has been performed.  
- Verify `work_units >= 1` before executing `form_core` (resources show 24 work units available initially).  
- Use `finish_work_order` as specified in `initial_observation`; other submission tools like `deliver` are not applicable here.  

Current observations and environment feedback always override this skill.