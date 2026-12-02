# Install Print for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready` and submit the workstation for delivery.

## Possible Strategies
1. **Inspect the current state** to confirm `print_ready` is not already available.
2. **Install the Print component** using `install_print` if it is not ready.
3. **Submit the workstation** once `print_ready` is confirmed.

## Retrieved Lessons
- **Resource Management**: Ensure installations do not exceed available work units or release candidates.
- **Installation Validation**: Only install components that are missing and have no unmet prerequisites.
- **Prerequisite Checks**: Confirm that no other components are required for `print_ready` beyond the installed ones.

## Execution Checklist
1. **Inspect** the available outputs to verify `print_ready` is not already ready.
2. **Install Print** using `install_print` if `print_ready` is not present in `available_outputs`.
3. **Submit** the workstation with `submit_installation` once all required outputs are confirmed.

## Cautions
- **Single-Use Installation**: Installing a component that is already ready voids the image. Always verify readiness before installing.
- **Work Unit Constraints**: Ensure sufficient work units are available for installation.
- **Prerequisite Dependencies**: If `print_ready` depends on other components (e.g., `runtime_ready`), confirm they are already installed.
- **Submission Timing**: Submit only when all required outputs (`print_ready`) are confirmed as ready.

Current observations and environment feedback always override this skill.