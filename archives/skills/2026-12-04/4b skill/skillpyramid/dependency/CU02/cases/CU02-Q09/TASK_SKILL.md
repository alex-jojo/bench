# Install Preview and Print for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components to meet the required outputs, leveraging existing pre-installed components and dependency constraints.

## Possible Strategies
1. **Inspect Current State**: Verify which components are already ready using the `inspect` tool.
2. **Install Missing Components**: Install Preview and Print if they are not already ready, ensuring all prerequisites are met.
3. **Submit Installation**: Once all required outputs (export_ready, preview_ready, print_ready) are confirmed, submit the work order.

## Retrieved Lessons
- **Dependency Ordering**: Use the `installation-sequence-with-dependency-constraints` skill to ensure components are installed in the correct order.
- **Prerequisite Checks**: Always verify that a component's prerequisites are met before installation.
- **Single-Use Installations**: Avoid installing components that are already ready to prevent image voiding.

## Execution Checklist
1. **Inspect Available Outputs**:
   - Use `inspect` to confirm `preview_ready` and `print_ready` are not yet ready.
   - Verify that `layout_ready` is already installed (as per starting stock).

2. **Install Preview**:
   - Execute `install_preview` to install the Preview component.
   - Confirm `preview_ready` is now available in `available_outputs`.

3. **Install Print**:
   - Execute `install_print` to install the Print component.
   - Confirm `print_ready` is now available in `available_outputs`.

4. **Submit Installation**:
   - Use `submit_installation` to finalize the work order once all required outputs are ready.
   - Ensure `export_ready`, `preview_ready`, and `print_ready` are all confirmed as ready.

## Cautions
- **Prerequisite Validation**: Ensure `layout_ready` is installed before installing `preview_ready` to avoid missing prerequisites.
- **Work Unit Management**: Each installation consumes one work unit. Monitor remaining work units to avoid exceeding the limit.
- **Image Voiding**: Do not install components that are already ready or with missing prerequisites, as this voids the image and ends the order.
- **Single-Use Installations**: Install only the necessary components to meet the required outputs and avoid unnecessary steps.

Current observations and environment feedback always override this skill.