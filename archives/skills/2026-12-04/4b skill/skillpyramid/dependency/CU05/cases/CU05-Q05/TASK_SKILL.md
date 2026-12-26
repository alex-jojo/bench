# Install Preview and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to achieve the required outputs, ensuring all prerequisites are met and installations are performed in the correct sequence.

## Possible Strategies
1. **Inspect Current State**: Verify if Preview and Print are already ready using the `inspect` tool.
2. **Install Missing Components**: If either component is not ready, install them sequentially. 
3. **Submit When Ready**: Use `submit_installation` only after both components are confirmed as ready.

## Retrieved Lessons
- **Sequential Installation**: Follow the dependency chain to ensure prerequisites are met (e.g., `runtime_ready` is a prerequisite for `preview_ready`).
- **Prerequisite Checks**: Avoid installing components with unmet dependencies to prevent voiding the image.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to check if `preview_ready` and `print_ready` are already present.
2. **Install Preview if Missing**: If `preview_ready` is not present, install it using `install_preview`.
3. **Install Print if Missing**: If `print_ready` is not present, install it using `install_print`.
4. **Submit Installation**: Use `submit_installation` only when both `preview_ready` and `print_ready` are confirmed in `available_outputs`.

## Cautions
- **Prerequisite Verification**: Ensure no missing dependencies exist before installing any component.
- **Work Unit Management**: Install components only if work units are available to avoid failed attempts.
- **Avoid Redundancy**: Do not install components that are already ready, as this voids the image.
- **Submit Only When Ready**: Submit the workstation only after both required outputs are explicitly confirmed.