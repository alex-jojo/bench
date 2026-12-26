# Install Export for Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component to achieve the required output `export_ready` and submit the workstation when all necessary components are installed.

## Possible Strategies
1. **Inspect Current State**: Verify if `export_ready` is already available in `available_outputs`.
2. **Install Export if Needed**: Use `install_export` to install the component if it is not already ready.
3. **Submit Workstation**: Finalize the work order once `export_ready` is confirmed.

## Retrieved Lessons
- **Dependency-Driven Installation**: Ensure installations follow dependency rules to avoid voiding the image.
- **Single-Use Installations**: Only install components that are missing and have met all prerequisites.

## Execution Checklist
1. **Inspect Available Outputs**: Use `inspect` to check if `export_ready` is already present.
2. **Install Export**: If `export_ready` is not present, execute `install_export` to install the component.
3. **Submit Workstation**: Once `export_ready` is confirmed, use `submit_installation` to end the work order.

## Cautions
- **Prerequisite Check**: Ensure no missing prerequisites exist before installing `install_export`.
- **Resource Management**: Verify sufficient work units are available before installation.
- **No Redundant Installations**: Avoid reinstalling components that are already ready to prevent image voiding.
- **Submission Timing**: Submit only when all requested outputs (`export_ready`) are explicitly available in `available_outputs`.

Current observations and environment feedback always override this skill.