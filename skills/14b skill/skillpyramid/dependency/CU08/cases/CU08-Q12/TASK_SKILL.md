# Preview and Print Validation Submission  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Installation-validation for workstations where Preview and Print outputs are already present in starting_stock, requiring only verification and submission.  

## Possible Strategies  
Confirm required outputs (preview_ready AND print_ready) exist in available_outputs via inspection, avoid redundant installations, and submit directly. Leverage existing states declared in starting_stock.  

## Retrieved Lessons  
- **prerequisite-validation-sequential-dependency-management**: Avoid image voiding by checking existing states before any installation.  
- **print-installation-prerequisite-check**: Validate outputs exist in starting_stock before attempting installation steps.  
- **component-installation-prerequisite-management**: Trust starting_stock declarations unless inspection contradicts them.  

## Execution Checklist  
1. Use `inspect` to confirm `preview_ready` and `print_ready` are explicitly listed in `available_outputs`.  
2. If both outputs are confirmed, use `submit_installation` to finalize the work order.  
3. Do not attempt any installation steps, as required outputs are already present per starting_stock.  

## Cautions  
- Do not reinstall components already declared in starting_stock (e.g., `preview_ready`, `print_ready`). This will void the image.  
- Trust starting_stock declarations unless inspection reveals discrepancies.  
- Submit only when both required outputs are explicitly confirmed in `available_outputs`.  

Current observations and environment feedback always override this skill.