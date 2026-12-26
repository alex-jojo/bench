# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve print_ready, ensuring all prerequisites are met and no unnecessary components are installed.

## Possible Strategies
1. **Inspect Current State**: Use `inspect` to verify available outputs and remaining resources.
2. **Install Missing Component**: If `print_ready` is not already available, install the `print_ready` component using `install_print`.
3. **Submit Installation**: Once `print_ready` is confirmed, submit the work order.

## Retrieved Lessons
- Use `inspect` to check available outputs and ensure no missing prerequisites.
- Install `print_ready` directly if no dependencies are required (as per tool definitions).
- Avoid unnecessary installations to prevent voiding the image.

## Execution Checklist
1. **Inspect**: Confirm `print_ready` is not already available. If it is, skip installation.
2. **Install Print**: Execute `install_print` if `print_ready` is missing.
3. **Submit**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites for `install_print` (none are explicitly listed in tool definitions).
- **No Unnecessary Installs**: Avoid installing components beyond `print_ready` to prevent image voiding.
- **Single-Use Installation**: Installing a component already ready or with missing prerequisites voids the image. Confirm `print_ready` is not already ready before installing.
- **Submit Only When Ready**: Submit only after `print_ready` is confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.