# Install Preview for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve the required output `preview_ready` when it is not already present in the starting stock.

## Possible Strategies
1. **Inspect the current state** to confirm `preview_ready` is not already available.  
2. **Install the Preview component** using the `install_preview` tool.  
3. **Submit the workstation** once `preview_ready` is confirmed in `available_outputs`.  

## Retrieved Lessons
- **sequential-component-dependency-chain**: Install components in the correct order to avoid voiding the image. While Preview has no explicit dependencies, this skill reinforces the importance of verifying prerequisites.  
- **dependency-cu05-cu05-r07**: Confirm that `preview_ready` is achievable through direct installation, as demonstrated in valid trajectories.  
- **dependency-cu05-cu05-r08**: Verify that `preview_ready` is not already in the starting stock, as the supplier has not installed it.  

## Execution Checklist
1. **Inspect** the current `available_outputs` to confirm `preview_ready` is not present.  
2. **Install Preview** using `install_preview` (no prerequisites required).  
3. **Submit** the workstation via `submit_installation` once `preview_ready` is confirmed in `available_outputs`.  

## Cautions
- **Do not install** `preview_ready` if it is already in `available_outputs` (this voids the image).  
- **Always inspect** before installation to avoid redundant or invalid steps.  
- **Submit only** when all required outputs (`preview_ready`) are confirmed.  
- The `install_preview` tool is the only necessary action, as no other components are required for this task.  

Current observations and environment feedback always override this skill.