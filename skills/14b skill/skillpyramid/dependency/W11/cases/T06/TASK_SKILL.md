# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-production for generating `output:form_core` when starting stock contains no prior processing.  

## Possible Strategies  
Execute the `form_core` processing step directly, as no prerequisites are indicated in the starting stock. Validate output availability via inspection and submit using `finish_work_order`.  

## Retrieved Lessons  
- **dependency-w11-r02**: Confirms `form_core` produces `output:form_core` directly when no prior steps are required. Inspection validates post-processing state.  
- **dependency-w11-r20**: Highlights that submission via `finish_work_order` is required once the target output is confirmed, avoiding redundant processing.  

## Execution Checklist  
1. Use `inspect` to confirm starting_stock contains no prior outputs or operations.  
2. Execute `form_core` to generate `output:form_core` (consumes 1 work unit).  
3. Use `inspect` again to verify `output:form_core` is in available_outputs.  
4. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Repeating `form_core` after successful execution will scrap the workpiece.  
- Ensure `work_units` ≥ 1 before executing `form_core`.  
- Do not interleave unrelated operations (e.g., `treat_core`, `assemble_unit`) as they may conflict with the single-step workflow.  

Current observations and environment feedback always override this skill.