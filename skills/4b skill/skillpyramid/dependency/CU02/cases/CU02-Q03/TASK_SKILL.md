# Install Print and Submit

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve `print_ready` and submit the workstation once the required output is confirmed.

## Possible Strategies
1. **Inspect current state** to verify `print_ready` is not already installed.  
2. **Install the Print component** using `install_print` if not ready.  
3. **Submit** the workstation via `submit_installation` after confirming `print_ready` is available.

## Retrieved Lessons
- **Install only required components**: Avoid over-installation by checking prerequisites (e.g., `runtime_ready` is already present).  
- **Dependency ordering**: Ensure components are installed in the correct sequence (e.g., `runtime_ready` is pre-installed).  
- **Single-use installation**: Installing a component already ready voids the image, so verify readiness before installation.

## Execution Checklist
1. **Inspect** the current image to confirm `print_ready` is not in `available_outputs`.  
2. **Install Print** using `install_print` (produces `print_ready`).  
3. **Submit** the workstation via `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite checks**: Ensure no missing dependencies (e.g., `runtime_ready` is already installed).  
- **Avoid over-installation**: Do not install unnecessary components beyond `print_ready`.  
- **Submit only when ready**: Verify `print_ready` is present before submission to prevent image voiding.  

Current observations and environment feedback always override this skill.