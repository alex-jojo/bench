# Shape Joint with Prerequisite Validation  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-process: Produce `output:shape_joint` by validating prerequisites and executing required steps to avoid workpiece scrapping.  

## Possible Strategies  
1. Validate if `activate_joint` is required for `shape_joint` using prerequisite checks.  
2. Execute `activate_joint` if needed as a prerequisite.  
3. Execute `shape_joint` to produce the target output.  
4. Submit via `finish_work_order` once the target is confirmed.  

## Retrieved Lessons  
- **validate-prerequisites**: Confirm required inputs (e.g., `output:activate_joint`) are present before executing `shape_joint`.  
- **dependency-w02-r12**: Ensure `activate_joint` is completed before attempting `shape_joint`.  
- **dependency-w02-r03**: Use prerequisite validation to avoid irreversible failure when executing tools like `activate_joint`.  

## Execution Checklist  
1. **Inspect** current `available_outputs` to determine if `output:activate_joint` exists.  
2. If `output:activate_joint` is missing:  
   a. Validate prerequisites for `activate_joint` (no inputs required, per tool definition).  
   b. Execute `activate_joint` to produce `output:activate_joint`.  
3. Validate prerequisites for `shape_joint` to confirm `output:activate_joint` is available.  
4. Execute `shape_joint` to produce `output:shape_joint` (consumes 1 work unit and 1 call).  
5. **Inspect** again to confirm `output:shape_joint` is in `available_outputs`.  
6. Submit via `finish_work_order` to complete the work order.  

## Cautions  
- Never repeat a failed operation (e.g., re-running `shape_joint` after failure will scrap the workpiece).  
- Always validate prerequisites before executing `shape_joint` or `activate_joint`.  
- Use `inspect` to verify outputs after each step to avoid assumptions about `available_outputs`.  

Current observations and environment feedback always override this skill.