# Install Print for Target Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` and submit the workstation once the target is met.

## Possible Strategies
1. **Check Readiness**: Verify if `print_ready` is already available in the starting stock.  
2. **Install if Missing**: Use `install_print` to install the component if it is not already ready.  
3. **Submit**: Confirm `print_ready` is present and submit the workstation to complete the task.

## Retrieved Lessons
- **sequential-component-installation-schema**: Follow prerequisite-driven installation sequences to ensure component readiness.  
- **dependency-cu08-cu08-r16**: Focus on target components (e.g., `print_ready`) and avoid unnecessary installations.  
- **dependency-cu08-cu08-r01**: Validate component readiness before installation to prevent irreversible failures.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `print_ready` is not already in `available_outputs`.  
2. **Install Print**: Execute `install_print` to install the component.  
3. **Verify Readiness**: After installation, ensure `print_ready` is present in `available_outputs`.  
4. **Submit**: Use `submit_installation` to finalize the work order once `print_ready` is confirmed.

## Cautions
- **Single-Use Installation**: Installing a component that is already ready voids the image. Always check `available_outputs` before installation.  
- **Prerequisite Check**: Ensure no missing dependencies for `print_ready` (e.g., `runtime_ready` is already installed).  
- **Resource Constraints**: Monitor work units and release candidates to avoid exceeding limits.  
- **Submission Timing**: Submit only after all required outputs (`print_ready`) are confirmed as ready.  

Current observations and environment feedback always override this skill.