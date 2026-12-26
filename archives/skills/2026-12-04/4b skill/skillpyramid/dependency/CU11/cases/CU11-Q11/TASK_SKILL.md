# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required output of `preview_ready` and `print_ready`, leveraging existing ready components and adhering to dependency rules.

## Possible Strategies
1. **Validate Current State**: Check if `preview_ready` and `print_ready` are already available. If not, proceed with installation.
2. **Install Preview**: Use `install_preview` to install the component, ensuring no prerequisites are missing.
3. **Install Print**: Use `install_print` to install the component, ensuring all prerequisites (e.g., `runtime_ready`, `text_ready`) are already installed.
4. **Submit**: Finalize the work order once both components are confirmed ready.

## Retrieved Lessons
- **dependency-driven-installation-workflow**: Validate prerequisites before installation to avoid voiding the image.
- **dependency-cu11-cu11-r14**: Install only required components and ensure prerequisites are met to avoid irreversible failures.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `preview_ready` and `print_ready` are not already available.
2. **Install Preview**: Execute `install_preview` if not ready. This component does not require additional prerequisites beyond the starting stock.
3. **Install Print**: Execute `install_print` if not ready. Ensure all prerequisites (e.g., `runtime_ready`, `text_ready`) are already installed from the starting stock.
4. **Submit**: Use `submit_installation` once both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Single-Use Installations**: Installing a component that is already ready voids the image. Always check availability before installing.
- **Prerequisite Validation**: Ensure all required components for `print_ready` (e.g., `runtime_ready`, `text_ready`) are already installed from the starting stock.
- **Resource Management**: Track work units and calls to minimize consumption, as each installation consumes one work unit.
- **Dependency Conflicts**: If `print_ready` fails due to missing prerequisites, the image is voided. Ensure all dependencies are met before installation.