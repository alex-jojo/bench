# Install Export for Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready` and submit the workstation when the target is met.

## Possible Strategies
1. **Inspect the current state** to confirm `export_ready` is not already available.
2. **Install the Export component** using the `install_export` tool if it is not ready.
3. **Submit the workstation** once `export_ready` is confirmed in `available_outputs`.

## Retrieved Lessons
- **Sequential Installation**: Follow dependency chains to ensure components are installed in a valid order (e.g., `install_export` is installed after other components if dependencies exist).
- **Required Output Check**: Confirm `export_ready` is missing before installation to avoid voiding the image.

## Execution Checklist
1. **Inspect** the current image to verify `export_ready` is not already available.
2. **Install Export**: Use `install_export` to produce `export_ready` if it is not present.
3. **Submit**: Use `submit_installation` to finalize the order once `export_ready` is confirmed in `available_outputs`.

## Cautions
- **Avoid Invalid Installations**: Do not install a component that is already ready or missing prerequisites, as this voids the image.
- **Resource Management**: Ensure work units and call limits are respected to avoid irreversible failures.
- **Dependency Order**: If `export_ready` depends on other components (e.g., `runtime_ready`), install them first. However, in this task, `export_ready` is independent of other components.

Current observations and environment feedback always override this skill.