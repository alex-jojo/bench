# Install Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` and submit the workstation for completion.

## Possible Strategies
1. **Inspect the current state** to confirm whether `print_ready` is already available.  
2. **Install the Print component** if it is not already ready, ensuring no prerequisites are missing.  
3. **Submit the installation** once `print_ready` is confirmed as ready.

## Retrieved Lessons
- **Component-installation-dependency-sequence-management**: Ensure installations follow dependency rules and avoid redundant steps.  
- **dependency-cu11-cu11-r08**: Install only required components and verify prerequisites before installation.  
- **dependency-cu11-cu11-r12**: Avoid installing components that are not needed for the required output.  

## Execution Checklist
1. **Inspect** the workstation to check `available_outputs` and confirm `print_ready` is not already present.  
2. **Install `print_ready`** using `install_print` if it is missing.  
3. **Submit** the installation via `submit_installation` once `print_ready` is confirmed as ready.  

## Cautions
- **Prerequisite Check**: Ensure no missing dependencies (e.g., `runtime_ready`, `glyph_ready`) are present before installing `print_ready`.  
- **Single-Use Rule**: Do not install `print_ready` if it is already ready to avoid voiding the image.  
- **Resource Management**: Use work units efficiently and avoid unnecessary installations.  

Current observations and environment feedback always override this skill.