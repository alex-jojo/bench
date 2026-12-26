# Product-Orion Assembly Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Validate that all required components for product-orion are present in the starting_stock and submit directly if complete. If missing, execute minimal steps to fulfill requirements.  

## Possible Strategies  
1. Use `inspect` to confirm all required outputs for product-orion are present in `available_outputs`.  
2. If all required outputs are present, submit via `finish_work_order`.  
3. If any required outputs are missing, execute the minimal necessary processing steps (e.g., `package_unit`, `tune_unit`) to fulfill the acceptance rule.  

## Retrieved Lessons  
- **dependency-w11-r20**: Direct submission is valid when the target output (product-orion) is confirmed in starting_stock, but prerequisite validation must occur first.  
- **dependency-w11-r18**: Product-orion acceptance requires all outputs in its fixed acceptance rule (likely including `assemble_unit`, `treat_core`, and other derived components).  
- **validate-processing-prerequisites**: Prevent redundant operations by checking existing outputs before executing any processing step.  

## Execution Checklist  
1. **Inspect** to read `available_outputs` and confirm which outputs are already present (e.g., `form_core`, `assemble_unit`, `treat_core`).  
2. **Validate prerequisites** for product-orion by cross-referencing `available_outputs` with the fixed acceptance rule (unknown, but inferred from starting_stock).  
3. If **all required outputs are present** (e.g., `assemble_unit`, `treat_core`, and others):  
   - Use `finish_work_order` to submit the product.  
4. If **any required outputs are missing** (e.g., `package_unit` or `tune_unit`):  
   - Execute the missing processing steps (e.g., `package_unit`, `tune_unit`) using the available tools.  
   - Reinspect to confirm all required outputs are now present.  
   - Submit via `finish_work_order`.  

## Cautions  
- Do not assume the product-orion acceptance rule includes only the listed starting_stock outputs—inspect to confirm.  
- Repeating completed operations (e.g., `form_core` after `output:form_core` exists) will irreversibly scrap the workpiece.  
- If `finish_work_order` fails, inspect to identify the missing output and execute it before resubmitting.  

Current observations and environment feedback always override this skill.