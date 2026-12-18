# Preview and Print Workstation Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify Preview and Print components are ready and submit the workstation configuration.

## Possible Strategies
Confirm `preview_ready` and `print_ready` are available through inspection, then submit the installation.

## Retrieved Lessons
- **Prerequisite Validation**: Ensure no missing dependencies (from dependency-cu09-cu09-r11)
- **Single-Use Installation**: Avoid reinstalling already-ready components (from dependency-cu09-cu09-r06)
- **Submission Condition**: Submit only when both required outputs are confirmed (from sequential-component-installation-screen)

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are in `available_outputs`  
2. **Verify Work Units**: Ensure sufficient work units remain (initial 11, minimal usage expected)  
3. **Submit Installation**: Execute `submit_installation` when both required outputs are confirmed  

## Cautions
- Installing already-ready components will void the image  
- Work units are limited (11 available)  
- Submission requires both `preview_ready` and `print_ready` to be explicitly confirmed in `available_outputs`  

Current observations and environment feedback always override this skill.