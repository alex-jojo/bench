# Shaped Joint Production (Direct Path)  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Directly produce `output:shape_joint` when the starting stock contains no pre-existing processed components, leveraging the joint-shaping station without prerequisite validation steps.  

## Possible Strategies  
Execute `shape_joint` directly since no prior operations are required when starting_stock is explicitly empty. Verify output availability via inspection before submission.  

## Retrieved Lessons  
- **dependency-w12-r04**: Confirms that `shape_joint` can be executed directly if `activate_joint` is not required (applicable here due to empty starting_stock).  
- **dependency-w12-r12**: Validates that no prior steps (e.g., `treat_core`, `form_core`) are needed when starting_stock is unprocessed.  

## Execution Checklist  
1. Use `inspect` to confirm `starting_stock` contains no pre-existing outputs.  
2. Execute `shape_joint` to produce `output:shape_joint`.  
3. Use `inspect` again to verify `output:shape_joint` is available in `available_outputs`.  
4. Submit via `finish_work_order` once verification is complete.  

## Cautions  
- Do not assume prerequisites like `activate_joint` or `treat_core` are required when `starting_stock` explicitly states none are present.  
- Avoid using tools like `calibrate_bench` or `treat_core` unless inspection reveals missing dependencies.  
- Submission must occur only after `inspect` confirms `output:shape_joint` is available.  

Current observations and environment feedback always override this skill.