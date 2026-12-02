# Confirm and Submit Preview/Print Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Validate that Preview and Print components are already supplier-locked and ready, then submit the workstation without additional installations.

## Possible Strategies
1. Inspect available outputs to confirm `preview_ready` and `print_ready` are already present.  
2. Submit the installation immediately since no further components are required.  

## Retrieved Lessons
- **dependency-driven-installation-workflow**: Validate prerequisites before submission.  
- **dependency-cu11-cu11-r11**: Check starting stock for required outputs.  

## Execution Checklist
1. **Inspect** the current image to confirm `preview_ready` and `print_ready` are in `available_outputs`.  
2. **Submit** the installation using `submit_installation` when both outputs are verified.  

## Cautions
- Do not attempt to install Preview or Print again as they are already supplier-locked and ready.  
- Invalid installations (e.g., reinstalling ready components) will void the image.  
- Current observations and environment feedback always override this skill.