# Preview and Print Delivery Verification  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Verify component readiness for submission when target outputs (preview_ready AND print_ready) are already present in the starting_stock, avoiding unnecessary installations.  

## Possible Strategies  
- Leverage existing readiness from starting_stock as confirmed by inspection  
- Follow prerequisite validation patterns to ensure no hidden dependencies require additional installations  
- Use inspection to confirm availability before submission  

## Retrieved Lessons  
- **Component Installation Prerequisite Chain Pattern**: Confirms the need to validate dependencies through inspection before any installation attempt  
- **Component Installation Prerequisite Chain Validation**: Emphasizes sequential validation to prevent image voiding  
- **Dependency-CU12-CU12-R12**: Highlights the importance of checking for unmet prerequisites even when partial dependencies appear satisfied  

## Execution Checklist  
1. **Inspect** available_outputs to confirm preview_ready and print_ready are already present in starting_stock  
2. **Validate** no missing prerequisites for preview_ready/print_ready (e.g., layout_ready, runtime_ready) require additional installations  
3. **Submit** using submit_installation when both required outputs are confirmed as ready  

## Cautions  
- Avoid reinstalling preview_ready/print_ready as this would void the image  
- Ensure no hidden dependencies (e.g., layout_ready) require installation despite appearing satisfied  
- Prioritize inspection over installation when verifying readiness  
- Use the fewest calls by reusing existing outputs from starting_stock  

Current observations and environment feedback always override this skill.