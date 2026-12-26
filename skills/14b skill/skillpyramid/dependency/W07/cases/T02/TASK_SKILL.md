# Form Core Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct output production for core-forming when starting stock has no prior processing.  

## Possible Strategies  
Execute the `form_core` tool directly to generate the required `output:form_core`, as no prerequisites are listed in the starting stock. Follow a minimal sequence of inspection → processing → verification → submission.  

## Retrieved Lessons  
- **dependency-w07-r02**: Confirmed that `form_core` is sufficient to produce `output:form_core` when starting stock lacks it.  
- **dependency-w07-r01**: Submission via `finish_work_order` is valid once the target output is available.  

## Execution Checklist  
1. Use `inspect` to confirm `output:form_core` is not already present in `available_outputs`.  
2. Execute `form_core` (costs 1 work unit).  
3. Use `inspect` again to verify `output:form_core` is now available.  
4. Submit via `finish_work_order` when the target is met.  

## Cautions  
- Avoid executing unrelated tools like `treat_core` or `calibrate_bench` as they are irrelevant to this target.  
- Ensure at least 1 work unit remains (current: 24 units available).  
- Repeating `form_core` after success will scrap the workpiece.  

Current observations and environment feedback always override this skill.