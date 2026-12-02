# Install Preview and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs `preview_ready` and `print_ready`, leveraging existing installed components and adhering to dependency constraints.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already installed and which are missing.
2. **Install Missing Components**: Install `preview_ready` and `print_ready` in the correct order, respecting any dependencies.
3. **Submit Upon Completion**: Once both components are installed, submit the work order.

## Retrieved Lessons
- **Dependency Management**: Ensure `preview_ready` is installed after `layout_ready` (already present in starting stock).
- **Single-Use Installation**: Avoid installing components that are already ready to prevent voiding the image.
- **Resource Constraints**: Use work units efficiently, as each installation consumes one.

## Execution Checklist
1. **Inspect** the current state to confirm `preview_ready` and `print_ready` are not yet installed.
2. **Install Preview**: Use `install_preview` to install the Preview component. This requires `layout_ready` (already installed).
3. **Install Print**: Use `install_print` to install the Print component. No prerequisites are explicitly required beyond the starting stock.
4. **Submit**: Once both `preview_ready` and `print_ready` are confirmed installed, use `submit_installation` to end the work order.

## Cautions
- **Prerequisite Check**: Ensure all dependencies for `preview_ready` (e.g., `layout_ready`) are already installed before attempting installation.
- **Work Unit Limit**: Each installation consumes one work unit. Plan installations to stay within the available 11 work units.
- **Avoid Redundant Installations**: Do not install components that are already ready, as this voids the image.
- **Dependency Order**: Follow the dependency order specified in retrieved skills (e.g., `layout_ready` must be installed before `preview_ready`).

Current observations and environment feedback always override this skill.