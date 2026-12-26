# Direct Core Formation Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Single-step core formation for output:form_core when starting_stock indicates no prior processing.  

## Possible Strategies  
Directly execute `form_core` as the sole required operation, leveraging the absence of prerequisites. Validate output availability via inspection before submission.  

## Retrieved Lessons  
- **dependency-w12-r01** ("Direct Core Treatment for Treated Core Output"): Confirms that when starting_stock has no prior processing, direct execution of the target operation (here, `form_core`) suffices.  
- **prerequisite-dependency-management**: Emphasizes verifying starting_stock status and avoiding redundant operations like calibration or assembly, which are irrelevant to this target.  

## Execution Checklist  
1. **Inspect** to confirm `starting_stock` contains no prior outputs (e.g., `output:form_core`, `output:treat_core`).  
2. **Execute `form_core`** to generate the required output.  
3. **Inspect** again to verify `output:form_core` appears in `available_outputs`.  
4. **Submit** via `finish_work_order` once the target output is confirmed.  

## Cautions  
- Avoid executing operations like `calibrate_bench` or `assemble_unit` as they are irrelevant to this task and may consume unnecessary work units.  
- Ensure `form_core` is executed only once; repeating it will scrap the workpiece.  
- Confirm `starting_stock` has no prior outputs before proceeding—failure to do so may indicate unmet prerequisites.  

Current observations and environment feedback always override this skill.