# Install Print for Ready

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the target output `print_ready` and submit the workstation.

## Possible Strategies
1. **Check Readiness**: Use `inspect` to verify if `print_ready` is already available in `available_outputs`.
2. **Install if Needed**: If `print_ready` is not present, install it using `install_print`.
3. **Submit**: Confirm all required outputs are ready and submit the workstation via `submit_installation`.

## Retrieved Lessons
- **ordered-component-installation-for-output**: Install components in the correct sequence to avoid voiding the image.
- **dependency-cu06-cu06-r14**: Ensure all prerequisites are met before installing `print_ready` to prevent failure.

## Execution Checklist
1. **Inspect Current State**: 
   - Use `inspect` to check `available_outputs` and confirm `print_ready` is not already present.
2. **Install Print**: 
   - If `print_ready` is not in `available_outputs`, execute `install_print`.
   - This action produces `print_ready` and consumes one work unit.
3. **Submit Workstation**: 
   - Verify that `print_ready` is now in `available_outputs`.
   - Execute `submit_installation` to end the work order.

## Cautions
- **Prerequisite Check**: Ensure all required components (e.g., `layout_ready`, `runtime_ready`) are already installed before attempting `install_print`.
- **Single-Use Installation**: Do not reinstall `print_ready` if it is already ready, as this will void the image.
- **Resource Management**: Monitor remaining work units and calls to avoid exceeding limits.
- **Submission Validation**: Submit only when `print_ready` is explicitly installed and all required outputs are fulfilled.

Current observations and environment feedback always override this skill.