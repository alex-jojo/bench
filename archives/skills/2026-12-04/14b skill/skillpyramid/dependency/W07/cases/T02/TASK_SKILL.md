# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-processing-output: Generate the `output:form_core` target from unprocessed stock with minimal steps.  

## Possible Strategies  
1. Execute `form_core` directly if starting stock has no prior operations (as confirmed by `inspect`).  
2. Verify output availability via `inspect` before submission.  
3. Submit via `finish_work_order` once `output:form_core` is confirmed.  

## Retrieved Lessons  
- **dependency-w07-r02**: Confirmed that `form_core` can be executed directly from unprocessed stock to produce the required output.  
- **sequential-manufacturing-workflow-with-prerequisites**: Emphasized the need to avoid repeating operations and validate prerequisites (here, none are required).  

## Execution Checklist  
1. **Inspect** to confirm `starting_stock` has no prior operations and `output:form_core` is absent.  
2. **Execute `form_core`** (consumes 1 work unit; ensure `work_units >= 1`).  
3. **Inspect again** to verify `output:form_core` is in `available_outputs`.  
4. **Submit** using `finish_work_order` only after confirmation.  

## Cautions  
- Repeating `form_core` after success will scrap the workpiece.  
- Ensure at least 1 work unit is available before executing `form_core`.  
- Do not use `deliver` for local orders targeting `output:form_core` (use `finish_work_order` instead).  

Current observations and environment feedback always override this skill.