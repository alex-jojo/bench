# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Produce `output:form_core` using the `form_core` tool when no prior processing has been performed on the workpiece.  

## Possible Strategies  
Directly execute `form_core` after confirming no prerequisites are required (via `validate-prerequisites` logic), as the starting stock is unprocessed.  

## Retrieved Lessons  
- **validate-prerequisites**: Ensures tool execution only when prerequisites are satisfied (though none are required here).  
- **dependency-w02-r02**: Confirms direct execution is valid when `starting_stock` contains no prior outputs.  
- **process-with-prerequisite-validation**: Prevents irreversible failure by verifying inputs before processing.  

## Execution Checklist  
1. Use `inspect` to confirm `available_outputs` is empty (no prior processing).  
2. Execute `form_core` to produce `output:form_core` (consumes 1 work unit and 1 call).  
3. Use `inspect` again to verify `output:form_core` is in `available_outputs`.  
4. Call `finish_work_order` to submit the completed workpiece.  

## Cautions  
- Do not assume hidden prerequisites from `starting_stock`—explicitly validate via `inspect`.  
- Ensure `work_units` ≥1 before executing `form_core`.  
- Reusing outputs from other tasks may cause permanent scrapping.  
- Submit only after confirming `output:form_core` is available.  

Current observations and environment feedback always override this skill.