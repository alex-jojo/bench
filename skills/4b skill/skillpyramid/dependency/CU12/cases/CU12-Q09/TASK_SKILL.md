# Install Export, Preview, and Print

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to fulfill the required outputs, leveraging the pre-existing Export component and managing work unit constraints.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using the `inspect` tool.
2. **Install Missing Components**: Use `install_preview` and `install_print` if they are not already ready.
3. **Submit on Completion**: Once all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed, submit the installation.

## Retrieved Lessons
- **component-installation-dependency-chain**: Ensure components are installed in a valid sequence to avoid voiding the image.
- **dependency-chain-execution-framework**: Manage work units and dependencies to meet resource constraints.
- **dependency-cu12-cu12-r04**: Check for preinstallation readiness before installing components.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to confirm `preview_ready` and `print_ready` are not already present.
2. **Install Preview**: If `preview_ready` is not in `available_outputs`, execute `install_preview`.
3. **Install Print**: If `print_ready` is not in `available_outputs`, execute `install_print`.
4. **Submit Installation**: Once all required outputs are confirmed as ready, use `submit_installation`.

## Cautions
- **Avoid Installing Already Ready Components**: Installing a component that is already ready voids the image.
- **Manage Work Units**: Each installation consumes one work unit; ensure sufficient units remain.
- **Submit Only When Ready**: Submit only after all required outputs (`export_ready`, `preview_ready`, `print_ready`) are confirmed as ready.
- **Check Prerequisites**: Ensure no missing prerequisites exist for `install_preview` or `install_print` to avoid voiding the image.

Current observations and environment feedback always override this skill.