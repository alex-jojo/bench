# Tuning-Station Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Generate the `output:tune_unit` (tuning-station output) by validating prerequisites and executing the required processing steps, ensuring compliance with resource constraints and submission rules.  

## Possible Strategies  
1. Confirm the presence of `output:activate_joint` in starting_stock.  
2. Validate prerequisites for `tune_unit` using the shared `validate-processing-prerequisites` skill.  
3. Execute `tune_unit` if prerequisites are satisfied.  
4. Submit via `finish_work_order` when `output:tune_unit` is available.  

## Retrieved Lessons  
- **dependency-w11-r15** (Tuning-Station Output Prerequisites): Ensures prerequisite validation before attempting `tune_unit` execution.  
- **validate-processing-prerequisites**: Prevents redundant operations and confirms required inputs for processing steps.  
- **dependency-w11-r20** (Direct Submission When Target Output is Present): Validates whether direct submission is possible if prerequisites are already satisfied.  

## Execution Checklist  
1. Use `inspect` to confirm `output:activate_joint` is present in `available_outputs` (as per starting_stock).  
2. [reuse skill: validate-processing-prerequisites] to verify all prerequisites for `tune_unit` are explicitly met.  
   - If prerequisites are unmet (e.g., missing `output:calibrate_bench` or other dependencies), execute the required steps to fulfill them.  
3. Execute `tune_unit` to produce `output:tune_unit` (if prerequisites are confirmed).  
4. Use `finish_work_order` to submit the target output once `output:tune_unit` is available in `available_outputs`.  

## Cautions  
- Do not execute `tune_unit` without explicit confirmation of prerequisites via `validate-processing-prerequisites`.  
- Avoid repeating operations like `activate_joint` if `output:activate_joint` is already present in starting_stock.  
- Submission must only occur when `output:tune_unit` is explicitly available in `available_outputs`.  
- Repeating completed operations (e.g., `tune_unit` after success) will irreversibly scrap the workpiece.  

Current observations and environment feedback always override this skill.