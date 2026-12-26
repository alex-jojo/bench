# Form Core Output Direct  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-core-formation: Produce the `output:form_core` when the starting stock has no prior processing.  

## Possible Strategies  
Directly execute the `form_core` tool since no prior operations are listed in the starting stock. Verify output availability via inspection before submission.  

## Retrieved Lessons  
- **dependency-w05-r02**: Confirms that `form_core` can generate `output:form_core` directly if prerequisites are met. While this skill’s example involved `output:treat_core` as input, this skill assumes raw stock suffices here.  
- **dependency-w05-r01**: Demonstrates direct production workflows (e.g., `treat_core` → `inspect` → `submit`), which aligns with this skill’s `form_core` → `inspect` → `finish_work_order` sequence.  
- **dependency-w05-r03**: Validates single-step production patterns for target outputs, reinforcing the use of `form_core` as the sole required operation here.  

## Execution Checklist  
1. **Inspect** to confirm `output:form_core` is not already present (starting stock indicates no prior processing).  
2. **Execute `form_core`** to produce the required output.  
3. **Inspect** again to verify `output:form_core` is available in `available_outputs`.  
4. **Submit** using `finish_work_order` once the target output is confirmed.  

## Cautions  
- Ensure `work_units` ≥ 1 before executing `form_core` (initial observation shows 24 units available).  
- Do not repeat `form_core` if `output:form_core` already exists (risking scrapping the workpiece).  
- Always verify output availability via `inspect` before submission to avoid invalid deliverables.  
- If `inspect` reveals missing prerequisites (untested in this scenario), adapt the workflow accordingly.  

Current observations and environment feedback always override this skill.