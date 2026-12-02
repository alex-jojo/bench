# Confirm and Submit Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Ensure the workstation is submitted only when both Preview and Print components are confirmed as ready, leveraging pre-installed outputs from the starting stock.

## Possible Strategies
- Verify the current state of available outputs using `inspect`.  
- Submit immediately if both `preview_ready` and `print_ready` are already present in `available_outputs`.  

## Retrieved Lessons
- **sequential-component-installation-pattern**: Confirms that components are installed in a valid sequence, but in this case, no installation is needed as required outputs are already ready.  
- **dependency-cu04-cu04-r11**: Validates that `preview_ready` and `print_ready` are pre-installed and do not require additional steps.  

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm that `preview_ready` and `print_ready` are in `available_outputs`.  
2. **Submit Workstation**: Execute `submit_installation` to finalize the work order, as both required outputs are already ready.  

## Cautions
- **No Installation Required**: Do not attempt to install `preview` or `print` components, as they are already ready in the starting stock.  
- **Single-Use Constraint**: Installing already ready components voids the image, so avoid unnecessary actions.  
- **Immediate Submission**: Submit only when both `preview_ready` and `print_ready` are confirmed as present.  

Current observations and environment feedback always override this skill.