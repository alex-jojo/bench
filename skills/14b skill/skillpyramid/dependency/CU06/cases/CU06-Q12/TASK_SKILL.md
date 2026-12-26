# Preview and Print Validation Submission  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Validation-and-submission for workstations where `preview_ready` and `print_ready` are already present in `starting_stock`, requiring no additional installations.  

## Possible Strategies  
1. Confirm `preview_ready` and `print_ready` are explicitly listed in `starting_stock`  
2. Use `inspect` to verify availability in `available_outputs`  
3. Execute `submit_installation` immediately without intermediate installations  

## Retrieved Lessons  
- **layout-installation-with-dependency-chain**: Confirms prerequisite validation patterns for component readiness  
- **dependency-cu06-cu06-r19**: Validates output verification approach for pre-existing components  

## Execution Checklist  
1. Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`  
2. Verify no missing prerequisites (all dependencies are satisfied per `starting_stock`)  
3. Execute `submit_installation` to finalize the work order  

## Cautions  
- Never install `preview_ready` or `print_ready` when they are already present in `starting_stock` (will void the image)  
- Ensure submission occurs only after verifying both required outputs are explicitly ready  
- Do not consume work units on unnecessary installations when targets are already satisfied  

Current observations and environment feedback always override this skill.