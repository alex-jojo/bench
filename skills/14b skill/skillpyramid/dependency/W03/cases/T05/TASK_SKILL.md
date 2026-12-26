# Activate Joint Directly  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Single-step output generation for `output:activate_joint` when no prerequisites are indicated by the starting stock.  

## Possible Strategies  
Directly execute the `activate_joint` tool to generate the required output, as no prior processing steps are indicated in the starting stock. Submit via `finish_work_order` after successful activation.  

## Retrieved Lessons  
- **dependency-w03-r03** confirms that when `output:activate_joint` is the target and no prior processing is required, the `activate_joint` tool can be executed directly.  
- **dependency-w03-r19** shows that joint processing (`activate_joint`) can be a standalone step for certain targets, though additional steps may be required for others.  
- **dependency-w03-r04** implies that `output:activate_joint` may be a prerequisite for other steps, but this is irrelevant here since the target is solely the activated joint.  

## Execution Checklist  
1. Verify that `output:activate_joint` is not already present in the starting stock (it is not, per the task instruction).  
2. Execute `activate_joint` to generate the required output.  
3. Use `inspect` to confirm `output:activate_joint` is available and no errors occurred.  
4. Submit the work order using `finish_work_order`.  

## Cautions  
- Ensure no hidden prerequisites exist for `activate_joint` (e.g., fixture calibration or core treatment). The presence of `output:treat_core` in starting stock is unrelated to joint activation.  
- Repeating `activate_joint` after success will scrap the workpiece. Always confirm via `inspect` before submission.  

Current observations and environment feedback always override this skill.