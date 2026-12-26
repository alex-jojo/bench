# Verify and Submit Existing Components  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Component verification and submission when required outputs are already present in starting_stock.  

## Possible Strategies  
Confirm required outputs (preview_ready AND print_ready) are already present in starting_stock. Avoid redundant installations. Submit directly if verification succeeds.  

## Retrieved Lessons  
- **sequential-component-installation-with-runtime-prerequisites**: Emphasizes checking existing component states before installation to avoid voiding the image.  
- **component-installation-prerequisite-sequence**: Highlights verifying required outputs are already satisfied to prevent unnecessary operations.  
- **dependency-cu03-cu03-r16**: Warns against installing components that are already present in starting_stock, as this risks voiding the image.  

## Execution Checklist  
1. **Inspect** the current `available_outputs` to confirm `preview_ready` and `print_ready` are explicitly listed.  
2. **Verify** that no installation steps are required, as the starting_stock already includes the required outputs.  
3. **Submit** the work image using `submit_installation` if both `preview_ready` and `print_ready` are confirmed.  

## Cautions  
- Installing components that are already present in starting_stock (e.g., `preview_ready`, `print_ready`) will **permanently void the image**.  
- Must **inspect available_outputs** before submission to ensure required outputs are explicitly ready.  
- Do not attempt installations if the required outputs are already satisfied, as this wastes work units and risks failure.  

Current observations and environment feedback always override this skill.