# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required `print_ready` output when it's missing, ensuring all prerequisites are met and submission occurs only when the output is ready.

## Possible Strategies
1. **Check Availability**: Verify if `print_ready` is already in `starting_stock`. If not, proceed to install the Print component.
2. **Install Print**: Use the `install_print` tool to install the Print component, which produces `print_ready`.
3. **Submit**: Once `print_ready` is confirmed in `available_outputs`, submit the installation using `submit_installation`.

## Retrieved Lessons
- **Sequential Installation**: Follow the dependency chain logic from `sequential-component-installation-with-dependency-chains` to ensure no missing prerequisites.
- **Starting Stock Verification**: Use `dependency-cu10-cu10-r14` to confirm that `print_ready` is not already in `starting_stock`.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to verify `available_outputs` and confirm `print_ready` is not present.
2. **Install Print**: Execute `install_print` to install the Print component. This produces `print_ready`.
3. **Verify Installation**: After installation, inspect again to confirm `print_ready` is in `available_outputs`.
4. **Submit**: Use `submit_installation` to finalize the order once `print_ready` is ready.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist before installing `print_ready`. The starting stock includes `runtime_ready`, which may be a prerequisite, but no explicit dependencies are defined in the task.
- **Resource Management**: Use work units efficiently. Installing `print_ready` consumes one work unit and one call.
- **Single-Use Installation**: Do not reinstall components or install with missing prerequisites, as this voids the image and ends the order.
- **Submission Timing**: Submit only when `print_ready` is explicitly ready in `available_outputs`.

Current observations and environment feedback always override this skill.