# Product-Orion Assembly and Submission  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble and submit a qualified product-orion product using preloaded core and joint components, ensuring compliance with acceptance rules.  

## Possible Strategies  
1. **Validate prerequisites** via inspection to confirm preloaded outputs (treated core, activated joint, formed core, shaped joint).  
2. **Execute assemble_unit** if the assembly output is missing, as it is likely required for product-orion acceptance.  
3. **Reinspect** to confirm all required outputs are available.  
4. **Submit** via `finish_work_order` once all acceptance criteria are met.  

## Retrieved Lessons  
- **workflow-composition-for-output-production**: Ensures processing steps are executed in a sequence that satisfies dependencies (e.g., `assemble_unit` after confirming preloaded components).  
- **dependency-w11-r18**: Highlights that `assemble_unit` and other steps may be required for product-orion, but submission failed in prior attempts due to incomplete validation.  
- **dependency-w11-r20**: Emphasizes direct submission when target outputs are validated, avoiding redundant processing.  

## Execution Checklist  
1. **Inspect** to confirm availability of `output:treat_core`, `output:activate_joint`, `output:form_core`, and `output:shape_joint` in starting_stock.  
2. If `output:assemble_unit` is not present, execute **assemble_unit** (costs 1 work unit).  
3. **Inspect** again to verify all required outputs for product-orion are available in `available_outputs`.  
4. Use **finish_work_order** to submit the product-orion once all acceptance rules are satisfied.  

## Cautions  
- Avoid redundant processing (e.g., re-running `form_core` if `output:treat_core` is already present).  
- Ensure `assemble_unit` is executed only if its output is missing, as it may be a prerequisite for product-orion acceptance.  
- Confirm `finish_work_order` is used only when all required outputs are validated to prevent submission rejection.  

Current observations and environment feedback always override this skill.