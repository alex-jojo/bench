# Preview and Print Submission Verification  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Verify that required outputs (preview_ready AND print_ready) are already present in starting_stock and submit the work order without unnecessary installations.  

## Possible Strategies  
1. Confirm that preview_ready and print_ready are explicitly listed in starting_stock.  
2. Use `inspect` to verify available_outputs matches required_output.  
3. Submit directly using `submit_installation` without installing additional components.  

## Retrieved Lessons  
- **component-installation-prerequisite-management**: Always validate that required outputs are present before attempting installation or submission.  
- **dependency-cu09-cu09-r06**: Prerequisite dependencies must be resolved before installation, but submission requires only verifying existing outputs.  
- **dependency-cu09-cu09-r16**: Output readiness must be confirmed via inspection to avoid invalid submission attempts.  

## Execution Checklist  
1. **Inspect** to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
2. **Verify** that no installation steps are needed since required_output matches starting_stock.  
3. **Submit** using `submit_installation` when verification succeeds.  

## Cautions  
- Installing components already present in starting_stock will void the image (e.g., reinstalling `preview_ready` or `print_ready`).  
- Ensure `required_output` exactly matches `available_outputs` before submission to avoid invalid_action_format errors.  
- Do not assume dependencies exist for components already listed in starting_stock.  

Current observations and environment feedback always override this skill.