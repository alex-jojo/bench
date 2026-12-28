# Install Print for Target

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required print_ready output, ensuring all dependencies are met and the task constraints are respected.

## Possible Strategies
1. **Check Available Outputs**: Confirm if print_ready is already available in the current image.
2. **Install Missing Components**: If print_ready is not ready, install it using the available tool.
3. **Submit When Ready**: Ensure all required outputs are fulfilled before submission.

## Retrieved Lessons
- **ordered-component-installation-for-output**: Ensure prerequisite components are installed in the correct sequence.
- **dependency-cu06-cu06-r14**: Validate that all prerequisites for print_ready are met before installation.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to verify if `print_ready` is already available.
2. **Install Print Component**: If `print_ready` is not available, call `install_print`.
3. **Submit Installation**: Once `print_ready` is confirmed, use `submit_installation`.

## Cautions
- **Avoid Reinstalling**: Do not reinstall components that are already ready to prevent voiding the image.
- **Check Dependencies**: Ensure all prerequisites for `print_ready` are installed before attempting installation.
- **Work Unit Management**: Use available work units efficiently to avoid resource exhaustion.

Current observations and environment feedback always override this skill.